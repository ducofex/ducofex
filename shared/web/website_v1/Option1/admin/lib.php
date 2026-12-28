<?php
declare(strict_types=1);

/**
 * Ducofex Industries — Web Admin Core Library
 * Handles bcrypt authentication storage, rate limiting, safe HTML DOM/attribute
 * editing across all 10 static pages, JSON-LD synchronization, and cPanel Git override persistence.
 */

const DFX_SITE_ROOT = __DIR__ . '/..';
const DFX_STORAGE_DIR = __DIR__ . '/storage';
const DFX_BACKUP_DIR = __DIR__ . '/storage/backups';
const DFX_AUTH_FILE = __DIR__ . '/storage/auth.json';
const DFX_RATELIMIT_FILE = __DIR__ . '/storage/ratelimit.json';
const DFX_OVERRIDES_FILE = __DIR__ . '/storage/overrides.json';
const DFX_DEFAULT_INITIAL_PASSWORD = 'Ducofex2026';

const DFX_ALLOWED_PAGES = [
    'index.html',
    'machines.html',
    'gen-1.html',
    'gen-2.html',
    'printing-3d.html',
    'printable-models.html',
    'partners.html',
    'about-us.html',
    'contact-us.html',
    'lokumai.html',
];

function dfx_ensure_storage(): void
{
    if (!is_dir(DFX_STORAGE_DIR)) {
        mkdir(DFX_STORAGE_DIR, 0700, true);
    }
    if (!is_dir(DFX_BACKUP_DIR)) {
        mkdir(DFX_BACKUP_DIR, 0700, true);
    }
}

function dfx_atomic_write_json(string $path, array $data): void
{
    dfx_ensure_storage();
    $tmp = $path . '.tmp.' . bin2hex(random_bytes(6));
    $encoded = json_encode($data, JSON_PRETTY_PRINT | JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);
    if ($encoded === false) {
        throw new RuntimeException('Failed to encode JSON.');
    }
    if (file_put_contents($tmp, $encoded, LOCK_EX) === false) {
        throw new RuntimeException('Failed to write temporary storage file.');
    }
    @chmod($tmp, 0600);
    if (!rename($tmp, $path)) {
        @unlink($tmp);
        throw new RuntimeException('Failed to commit storage file.');
    }
}

function dfx_get_auth_record(): array
{
    dfx_ensure_storage();
    if (!is_file(DFX_AUTH_FILE)) {
        $initial = [
            'password_hash' => password_hash(DFX_DEFAULT_INITIAL_PASSWORD, PASSWORD_BCRYPT, ['cost' => 12]),
            'updated_at' => gmdate('c'),
            'is_default' => true,
        ];
        dfx_atomic_write_json(DFX_AUTH_FILE, $initial);
        return $initial;
    }
    $raw = file_get_contents(DFX_AUTH_FILE);
    $decoded = is_string($raw) ? json_decode($raw, true) : null;
    if (!is_array($decoded) || empty($decoded['password_hash']) || !is_string($decoded['password_hash'])) {
        $fallback = [
            'password_hash' => password_hash(DFX_DEFAULT_INITIAL_PASSWORD, PASSWORD_BCRYPT, ['cost' => 12]),
            'updated_at' => gmdate('c'),
            'is_default' => true,
        ];
        dfx_atomic_write_json(DFX_AUTH_FILE, $fallback);
        return $fallback;
    }
    return $decoded;
}

function dfx_verify_password(string $password): bool
{
    $record = dfx_get_auth_record();
    return password_verify($password, $record['password_hash']);
}

function dfx_update_password(string $newPassword): void
{
    $record = [
        'password_hash' => password_hash($newPassword, PASSWORD_BCRYPT, ['cost' => 12]),
        'updated_at' => gmdate('c'),
        'is_default' => false,
    ];
    dfx_atomic_write_json(DFX_AUTH_FILE, $record);
}

function dfx_check_ratelimit(string $ip): int
{
    dfx_ensure_storage();
    $now = time();
    $window = 300; // 5 minutes
    $maxAttempts = 8;

    $data = [];
    if (is_file(DFX_RATELIMIT_FILE)) {
        $raw = file_get_contents(DFX_RATELIMIT_FILE);
        $parsed = is_string($raw) ? json_decode($raw, true) : null;
        if (is_array($parsed)) {
            $data = $parsed;
        }
    }

    $attempts = isset($data[$ip]) && is_array($data[$ip]) ? $data[$ip] : [];
    $attempts = array_values(array_filter($attempts, static fn($ts) => is_int($ts) && ($now - $ts) < $window));

    if (count($attempts) >= $maxAttempts) {
        $oldest = min($attempts);
        return max(1, $window - ($now - $oldest));
    }
    return 0;
}

function dfx_record_failed_login(string $ip): void
{
    dfx_ensure_storage();
    $now = time();
    $window = 300;
    $data = [];
    if (is_file(DFX_RATELIMIT_FILE)) {
        $raw = file_get_contents(DFX_RATELIMIT_FILE);
        $parsed = is_string($raw) ? json_decode($raw, true) : null;
        if (is_array($parsed)) {
            $data = $parsed;
        }
    }
    foreach ($data as $k => $list) {
        if (!is_array($list)) {
            unset($data[$k]);
            continue;
        }
        $filtered = array_values(array_filter($list, static fn($ts) => is_int($ts) && ($now - $ts) < $window));
        if ($filtered === []) {
            unset($data[$k]);
        } else {
            $data[$k] = $filtered;
        }
    }
    $data[$ip][] = $now;
    dfx_atomic_write_json(DFX_RATELIMIT_FILE, $data);
}

function dfx_clear_ratelimit(string $ip): void
{
    if (!is_file(DFX_RATELIMIT_FILE)) {
        return;
    }
    $raw = file_get_contents(DFX_RATELIMIT_FILE);
    $data = is_string($raw) ? json_decode($raw, true) : null;
    if (is_array($data) && isset($data[$ip])) {
        unset($data[$ip]);
        dfx_atomic_write_json(DFX_RATELIMIT_FILE, $data);
    }
}

function dfx_validate_page_name(string $page): string
{
    $clean = basename($page);
    if (!in_array($clean, DFX_ALLOWED_PAGES, true)) {
        throw new InvalidArgumentException('Invalid page selection.');
    }
    return $clean;
}

function dfx_esc_attr(string $val): string
{
    return htmlspecialchars($val, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8');
}

function dfx_extract_editable_fields(string $pageName): array
{
    $clean = dfx_validate_page_name($pageName);
    $path = DFX_SITE_ROOT . '/' . $clean;
    if (!is_file($path)) {
        throw new RuntimeException("Page not found: {$clean}");
    }
    $html = (string) file_get_contents($path);

    $fields = [];
    $pattern = '/<([a-zA-Z0-9]+)\b([^>]*\bdata-edit-id="([^"]+)"[^>]*)>/u';
    if (preg_match_all($pattern, $html, $matches, PREG_SET_ORDER)) {
        foreach ($matches as $m) {
            $tag = strtolower($m[1]);
            $attrs = $m[2];
            $editId = html_entity_decode($m[3], ENT_QUOTES | ENT_HTML5, 'UTF-8');

            $en = '';
            $tr = '';
            if (preg_match('/\bdata-i18n-en="([^"]*)"/u', $attrs, $em)) {
                $en = html_entity_decode($em[1], ENT_QUOTES | ENT_HTML5, 'UTF-8');
            }
            if (preg_match('/\bdata-i18n-tr="([^"]*)"/u', $attrs, $tm)) {
                $tr = html_entity_decode($tm[1], ENT_QUOTES | ENT_HTML5, 'UTF-8');
            }

            $fields[] = [
                'id' => $editId,
                'tag' => $tag,
                'en' => $en,
                'tr' => $tr,
                'is_placeholder' => str_contains($en, '[OWNER INPUT:') || str_contains($tr, '[SAHİP GİRİŞİ:'),
            ];
        }
    }
    return $fields;
}

/**
 * Applies { editId => ['en' => ..., 'tr' => ...] } updates safely to an HTML document string
 * and synchronizes Open Graph, Twitter Card, Product JSON-LD, and FAQPage JSON-LD blocks.
 */
function dfx_apply_edits_to_html(string $html, array $edits): string
{
    foreach ($edits as $editId => $pair) {
        if (!is_string($editId) || !is_array($pair)) {
            continue;
        }
        $enRaw = isset($pair['en']) && is_string($pair['en']) ? trim($pair['en']) : null;
        $trRaw = isset($pair['tr']) && is_string($pair['tr']) ? trim($pair['tr']) : null;
        if ($enRaw === null || $trRaw === null) {
            continue;
        }

        // Collapse accidental newlines inside attribute/title single-block copy to spaces
        $enClean = preg_replace('/\s+/u', ' ', $enRaw) ?? $enRaw;
        $trClean = preg_replace('/\s+/u', ' ', $trRaw) ?? $trRaw;

        $enEsc = dfx_esc_attr($enClean);
        $trEsc = dfx_esc_attr($trClean);
        $idQuoted = preg_quote(dfx_esc_attr($editId), '/');

        // 1. Handle void <meta ... data-edit-id="...">
        if ($editId === 'seo.description') {
            $html = (string) preg_replace_callback(
                '/<meta\b([^>]*\bdata-edit-id="' . $idQuoted . '"[^>]*)>/u',
                static function (array $m) use ($enEsc, $trEsc): string {
                    $attrs = $m[1];
                    $attrs = (string) preg_replace('/\bdata-i18n-en="[^"]*"/u', 'data-i18n-en="' . addcslashes($enEsc, '\\$') . '"', $attrs);
                    $attrs = (string) preg_replace('/\bdata-i18n-tr="[^"]*"/u', 'data-i18n-tr="' . addcslashes($trEsc, '\\$') . '"', $attrs);
                    $attrs = (string) preg_replace('/\bcontent="[^"]*"/u', 'content="' . addcslashes($enEsc, '\\$') . '"', $attrs);
                    return '<meta' . $attrs . '>';
                },
                $html,
                1
            );

            // Sync og:description & twitter:description
            $html = (string) preg_replace(
                '/(<meta\s+property="og:description"\s+content=")[^"]*(")/u',
                '${1}' . addcslashes($enEsc, '\\$') . '${2}',
                $html,
                1
            );
            $html = (string) preg_replace(
                '/(<meta\s+name="twitter:description"\s+content=")[^"]*(")/u',
                '${1}' . addcslashes($enEsc, '\\$') . '${2}',
                $html,
                1
            );
            continue;
        }

        // 2. Handle paired tags <tag ... data-edit-id="...">...</tag>
        $html = (string) preg_replace_callback(
            '/<([a-zA-Z0-9]+)\b([^>]*\bdata-edit-id="' . $idQuoted . '"[^>]*)>(.*?)<\/\1>/su',
            static function (array $m) use ($enEsc, $trEsc): string {
                $tag = $m[1];
                $attrs = $m[2];
                $attrs = (string) preg_replace('/\bdata-i18n-en="[^"]*"/u', 'data-i18n-en="' . addcslashes($enEsc, '\\$') . '"', $attrs);
                $attrs = (string) preg_replace('/\bdata-i18n-tr="[^"]*"/u', 'data-i18n-tr="' . addcslashes($trEsc, '\\$') . '"', $attrs);

                // Toggle .dfx-owner-input badge automatically when placeholder is resolved
                $stillPlaceholder = str_contains($enEsc, '[OWNER INPUT:') || str_contains($trEsc, '[SAHİP GİRİŞİ:');
                if (!$stillPlaceholder && preg_match('/\bclass="dfx-owner-input"/u', $attrs)) {
                    $attrs = (string) preg_replace('/\s*\bclass="dfx-owner-input"/u', '', $attrs);
                }

                return '<' . $tag . $attrs . '>' . $enEsc . '</' . $tag . '>';
            },
            $html,
            1
        );

        if ($editId === 'seo.title') {
            $html = (string) preg_replace(
                '/(<meta\s+property="og:title"\s+content=")[^"]*(")/u',
                '${1}' . addcslashes($enEsc, '\\$') . '${2}',
                $html,
                1
            );
            $html = (string) preg_replace(
                '/(<meta\s+name="twitter:title"\s+content=")[^"]*(")/u',
                '${1}' . addcslashes($enEsc, '\\$') . '${2}',
                $html,
                1
            );
        }
    }

    // Re-synchronize JSON-LD FAQPage & Product description if present
    $html = dfx_sync_json_ld($html);

    return $html;
}

function dfx_sync_json_ld(string $html): string
{
    // Extract current meta description
    $metaDesc = null;
    if (preg_match('/<meta\s+name="description"[^>]*\bcontent="([^"]*)"/u', $html, $dm)) {
        $metaDesc = html_entity_decode($dm[1], ENT_QUOTES | ENT_HTML5, 'UTF-8');
    }

    // Extract current FAQ pairs from data-edit-id="faq.<key>.q" and "faq.<key>.a"
    $faqQs = [];
    $faqAs = [];
    if (preg_match_all('/\bdata-edit-id="faq\.([^."]+)\.(q|a)"[^>]*\bdata-i18n-en="([^"]*)"/u', $html, $fm, PREG_SET_ORDER)) {
        foreach ($fm as $row) {
            $key = $row[1];
            $kind = $row[2];
            $val = html_entity_decode($row[3], ENT_QUOTES | ENT_HTML5, 'UTF-8');
            if ($kind === 'q') {
                $faqQs[$key] = $val;
            } else {
                $faqAs[$key] = $val;
            }
        }
    }

    return (string) preg_replace_callback(
        '/<script\s+type="application\/ld\+json">\s*(.*?)\s*<\/script>/su',
        static function (array $m) use ($metaDesc, $faqQs, $faqAs): string {
            $decoded = json_decode($m[1], true);
            if (!is_array($decoded) || empty($decoded['@type'])) {
                return $m[0];
            }
            if ($decoded['@type'] === 'Product' && $metaDesc !== null) {
                $decoded['description'] = $metaDesc;
            } elseif ($decoded['@type'] === 'FAQPage' && $faqQs !== []) {
                $entities = [];
                foreach ($faqQs as $k => $qText) {
                    if (isset($faqAs[$k])) {
                        $entities[] = [
                            '@type' => 'Question',
                            'name' => $qText,
                            'acceptedAnswer' => [
                                '@type' => 'Answer',
                                'text' => $faqAs[$k],
                            ],
                        ];
                    }
                }
                if ($entities !== []) {
                    $decoded['mainEntity'] = $entities;
                }
            } else {
                return $m[0];
            }
            $reencoded = json_encode($decoded, JSON_PRETTY_PRINT | JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);
            return "<script type=\"application/ld+json\">\n{$reencoded}\n</script>";
        },
        $html
    );
}

function dfx_load_overrides(): array
{
    if (!is_file(DFX_OVERRIDES_FILE)) {
        return ['pages' => [], 'globals' => []];
    }
    $raw = file_get_contents(DFX_OVERRIDES_FILE);
    $parsed = is_string($raw) ? json_decode($raw, true) : null;
    if (!is_array($parsed)) {
        return ['pages' => [], 'globals' => []];
    }
    $parsed['pages'] = isset($parsed['pages']) && is_array($parsed['pages']) ? $parsed['pages'] : [];
    $parsed['globals'] = isset($parsed['globals']) && is_array($parsed['globals']) ? $parsed['globals'] : [];
    return $parsed;
}

function dfx_backup_file(string $pageName, string $currentContent): void
{
    dfx_ensure_storage();
    $stamp = gmdate('Ymd_His');
    $backupPath = DFX_BACKUP_DIR . '/' . $pageName . '.' . $stamp . '.bak';
    @file_put_contents($backupPath, $currentContent, LOCK_EX);
    @chmod($backupPath, 0600);

    // Prune older backups beyond latest 25 files
    $files = glob(DFX_BACKUP_DIR . '/*.bak');
    if (is_array($files) && count($files) > 25) {
        sort($files);
        $toDelete = array_slice($files, 0, count($files) - 25);
        foreach ($toDelete as $old) {
            @unlink($old);
        }
    }
}

function dfx_touch_sitemap_lastmod(string $pageName): void
{
    $sitemapPath = DFX_SITE_ROOT . '/sitemap.xml';
    if (!is_file($sitemapPath)) {
        return;
    }
    $xml = (string) file_get_contents($sitemapPath);
    $loc = $pageName === 'index.html' ? 'https://ducofex.com/' : 'https://ducofex.com/' . $pageName;
    $today = gmdate('Y-m-d');
    $pattern = '/(<loc>' . preg_quote($loc, '/') . '<\/loc>\s*<lastmod>)[0-9]{4}-[0-9]{2}-[0-9]{2}(<\/lastmod>)/u';
    $updated = preg_replace($pattern, '${1}' . $today . '${2}', $xml, 1);
    if (is_string($updated) && $updated !== $xml) {
        file_put_contents($sitemapPath, $updated, LOCK_EX);
    }
}

function dfx_save_page_edits(string $pageName, array $edits, bool $recordOverride = true): void
{
    $clean = dfx_validate_page_name($pageName);
    $path = DFX_SITE_ROOT . '/' . $clean;
    if (!is_file($path)) {
        throw new RuntimeException("Page not found: {$clean}");
    }
    $original = (string) file_get_contents($path);
    $updated = dfx_apply_edits_to_html($original, $edits);

    if ($updated !== $original) {
        dfx_backup_file($clean, $original);
        $tmp = $path . '.tmp.' . bin2hex(random_bytes(5));
        if (file_put_contents($tmp, $updated, LOCK_EX) === false) {
            throw new RuntimeException("Unable to write {$clean}");
        }
        @chmod($tmp, 0644);
        if (!rename($tmp, $path)) {
            @unlink($tmp);
            throw new RuntimeException("Unable to commit {$clean}");
        }
        dfx_touch_sitemap_lastmod($clean);
    }

    if ($recordOverride) {
        $overrides = dfx_load_overrides();
        if (!isset($overrides['pages'][$clean]) || !is_array($overrides['pages'][$clean])) {
            $overrides['pages'][$clean] = [];
        }
        foreach ($edits as $id => $pair) {
            if (is_string($id) && is_array($pair) && isset($pair['en'], $pair['tr'])) {
                $overrides['pages'][$clean][$id] = [
                    'en' => (string) $pair['en'],
                    'tr' => (string) $pair['tr'],
                ];
            }
        }
        dfx_atomic_write_json(DFX_OVERRIDES_FILE, $overrides);
    }
}

function dfx_get_globals(): array
{
    $overrides = dfx_load_overrides();
    $saved = $overrides['globals'];
    return [
        'email' => $saved['email'] ?? 'info@ducofex.com',
        'instagram' => $saved['instagram'] ?? 'https://www.instagram.com/ducofex',
        'youtube' => $saved['youtube'] ?? 'https://www.youtube.com/@Ducofex',
        'linkedin' => $saved['linkedin'] ?? '',
        'x' => $saved['x'] ?? '',
        'github' => $saved['github'] ?? '',
    ];
}

function dfx_apply_globals(array $globals, bool $recordOverride = true): void
{
    $email = trim((string) ($globals['email'] ?? 'info@ducofex.com'));
    if (!filter_var($email, FILTER_VALIDATE_EMAIL)) {
        throw new InvalidArgumentException('Invalid official email address.');
    }

    $urls = [];
    foreach (['instagram', 'youtube', 'linkedin', 'x', 'github'] as $key) {
        $val = trim((string) ($globals[$key] ?? ''));
        if ($val !== '') {
            if (!preg_match('#^https://[^\s"<>\']+$#u', $val)) {
                throw new InvalidArgumentException("URL for {$key} must start with https://");
            }
        }
        $urls[$key] = $val;
    }

    if ($urls['youtube'] === '') {
        throw new InvalidArgumentException('YouTube URL cannot be empty.');
    }
    if ($urls['instagram'] === '') {
        throw new InvalidArgumentException('Instagram URL cannot be empty.');
    }

    // 1. Update global email, instagram, youtube anchors across all 10 pages + Organization JSON-LD on index.html
    foreach (DFX_ALLOWED_PAGES as $page) {
        $path = DFX_SITE_ROOT . '/' . $page;
        if (!is_file($path)) {
            continue;
        }
        $html = (string) file_get_contents($path);
        $orig = $html;

        $emailEsc = dfx_esc_attr($email);
        $igEsc = dfx_esc_attr($urls['instagram']);
        $ytEsc = dfx_esc_attr($urls['youtube']);

        $html = (string) preg_replace(
            '/<a\s+href="mailto:[^"]*"\s+data-global-social="email">[^<]*<\/a>/u',
            '<a href="mailto:' . $emailEsc . '" data-global-social="email">' . $emailEsc . '</a>',
            $html
        );
        if ($page === 'contact-us.html') {
            $html = (string) preg_replace(
                '/href="mailto:[^"?]+(\?subject=[^"]*)"/u',
                'href="mailto:' . $emailEsc . '${1}"',
                $html
            );
            $html = (string) preg_replace(
                '/(<a\s+class="dfx-link-arrow"\s+href="mailto:[^"]+"><span>)[^<]*(<\/span>)/u',
                '${1}' . $emailEsc . '${2}',
                $html
            );
        }
        $html = (string) preg_replace(
            '/<a\s+href="[^"]*"\s+target="_blank"\s+rel="noopener"\s+data-global-social="instagram">([^<]*)<\/a>/u',
            '<a href="' . $igEsc . '" target="_blank" rel="noopener" data-global-social="instagram">${1}</a>',
            $html
        );
        $html = (string) preg_replace(
            '/<a\s+href="[^"]*"\s+target="_blank"\s+rel="noopener"\s+data-global-social="youtube">([^<]*)<\/a>/u',
            '<a href="' . $ytEsc . '" target="_blank" rel="noopener" data-global-social="youtube">${1}</a>',
            $html
        );

        if ($page === 'index.html') {
            $sameAs = array_values(array_filter([
                $urls['instagram'],
                $urls['youtube'],
                $urls['linkedin'],
                $urls['x'],
                $urls['github'],
            ]));
            $html = (string) preg_replace_callback(
                '/<script\s+type="application\/ld\+json">\s*(.*?)\s*<\/script>/su',
                static function (array $m) use ($email, $sameAs): string {
                    $decoded = json_decode($m[1], true);
                    if (!is_array($decoded) || ($decoded['@type'] ?? '') !== 'Organization') {
                        return $m[0];
                    }
                    $decoded['contactPoint']['email'] = $email;
                    $decoded['sameAs'] = $sameAs;
                    $reencoded = json_encode($decoded, JSON_PRETTY_PRINT | JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);
                    return "<script type=\"application/ld+json\">\n{$reencoded}\n</script>";
                },
                $html
            );
        }

        if ($html !== $orig) {
            dfx_backup_file($page, $orig);
            file_put_contents($path, $html, LOCK_EX);
            dfx_touch_sitemap_lastmod($page);
        }
    }

    // 2. Also update LinkedIn, X, GitHub display rows on contact-us.html if provided
    $contactEdits = [];
    if ($urls['linkedin'] !== '') {
        $contactEdits['contact.social.linkedin'] = ['en' => $urls['linkedin'], 'tr' => $urls['linkedin']];
    }
    if ($urls['x'] !== '') {
        $contactEdits['contact.social.x'] = ['en' => $urls['x'], 'tr' => $urls['x']];
    }
    if ($urls['github'] !== '') {
        $contactEdits['contact.social.github'] = ['en' => $urls['github'], 'tr' => $urls['github']];
    }
    if ($contactEdits !== []) {
        dfx_save_page_edits('contact-us.html', $contactEdits, $recordOverride);
    }

    if ($recordOverride) {
        $overrides = dfx_load_overrides();
        $overrides['globals'] = [
            'email' => $email,
            'instagram' => $urls['instagram'],
            'youtube' => $urls['youtube'],
            'linkedin' => $urls['linkedin'],
            'x' => $urls['x'],
            'github' => $urls['github'],
        ];
        dfx_atomic_write_json(DFX_OVERRIDES_FILE, $overrides);
    }
}
