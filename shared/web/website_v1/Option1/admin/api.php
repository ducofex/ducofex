<?php
declare(strict_types=1);

require_once __DIR__ . '/lib.php';

// Security headers for Admin API
header('Content-Type: application/json; charset=utf-8');
header('X-Content-Type-Options: nosniff');
header('X-Frame-Options: DENY');
header('Cache-Control: no-store, no-cache, must-revalidate');
header('X-Robots-Tag: noindex, nofollow, noarchive');
header('Vary: Sec-Fetch-Site');

// Fetch Metadata cross-site request defense (modern-web-guidance security)
$secFetchSite = $_SERVER['HTTP_SEC_FETCH_SITE'] ?? '';
if ($secFetchSite !== '' && !in_array($secFetchSite, ['same-origin', 'none'], true)) {
    http_response_code(403);
    echo json_encode(['ok' => false, 'error' => 'Cross-site requests are forbidden.']);
    exit;
}

$isHttps = (!empty($_SERVER['HTTPS']) && $_SERVER['HTTPS'] !== 'off')
    || (strtolower((string) ($_SERVER['HTTP_X_FORWARDED_PROTO'] ?? '')) === 'https');

ini_set('session.use_strict_mode', '1');
session_name($isHttps ? '__Host-dfx_admin' : 'dfx_admin_sess');
session_set_cookie_params([
    'lifetime' => 0,
    'path' => '/',
    'secure' => $isHttps,
    'httponly' => true,
    'samesite' => 'Strict',
]);
session_start();

if (empty($_SESSION['csrf_token']) || !is_string($_SESSION['csrf_token'])) {
    $_SESSION['csrf_token'] = bin2hex(random_bytes(32));
}

function dfx_json_out(int $status, array $payload): never
{
    http_response_code($status);
    echo json_encode($payload, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);
    exit;
}

function dfx_read_json_body(): array
{
    $raw = file_get_contents('php://input');
    if (!is_string($raw) || trim($raw) === '') {
        return [];
    }
    $decoded = json_decode($raw, true);
    return is_array($decoded) ? $decoded : [];
}

function dfx_require_auth(): void
{
    if (empty($_SESSION['authenticated']) || $_SESSION['authenticated'] !== true) {
        dfx_json_out(401, ['ok' => false, 'error' => 'Authentication required.']);
    }
}

function dfx_require_csrf(): void
{
    $headerToken = $_SERVER['HTTP_X_CSRF_TOKEN'] ?? '';
    if (!is_string($headerToken) || !hash_equals($_SESSION['csrf_token'], $headerToken)) {
        dfx_json_out(403, ['ok' => false, 'error' => 'Invalid CSRF token. Reload the admin page.']);
    }
}

$action = (string) ($_GET['action'] ?? 'status');
$method = strtoupper((string) ($_SERVER['REQUEST_METHOD'] ?? 'GET'));
$clientIp = (string) ($_SERVER['REMOTE_ADDR'] ?? '0.0.0.0');

try {
    // Ensure auth file exists on disk (initializes Ducofex2026 bcrypt hash on very first visit)
    $authRecord = dfx_get_auth_record();

    if ($action === 'status' && $method === 'GET') {
        $authed = !empty($_SESSION['authenticated']) && $_SESSION['authenticated'] === true;
        dfx_json_out(200, [
            'ok' => true,
            'authenticated' => $authed,
            'csrf_token' => $_SESSION['csrf_token'],
            'pages' => $authed ? DFX_ALLOWED_PAGES : [],
            'is_default_password' => $authed ? (bool) ($authRecord['is_default'] ?? false) : null,
        ]);
    }

    if ($action === 'login' && $method === 'POST') {
        $waitSeconds = dfx_check_ratelimit($clientIp);
        if ($waitSeconds > 0) {
            dfx_json_out(429, [
                'ok' => false,
                'error' => "Too many failed attempts. Please wait {$waitSeconds} seconds.",
            ]);
        }

        $body = dfx_read_json_body();
        $password = (string) ($body['password'] ?? '');
        if ($password === '' || !dfx_verify_password($password)) {
            dfx_record_failed_login($clientIp);
            dfx_json_out(401, ['ok' => false, 'error' => 'Incorrect password.']);
        }

        dfx_clear_ratelimit($clientIp);
        session_regenerate_id(true);
        $_SESSION['authenticated'] = true;
        $_SESSION['csrf_token'] = bin2hex(random_bytes(32));

        dfx_json_out(200, [
            'ok' => true,
            'authenticated' => true,
            'csrf_token' => $_SESSION['csrf_token'],
            'pages' => DFX_ALLOWED_PAGES,
            'is_default_password' => (bool) ($authRecord['is_default'] ?? false),
        ]);
    }

    if ($action === 'logout' && $method === 'POST') {
        dfx_require_csrf();
        $_SESSION = [];
        if (ini_get('session.use_cookies')) {
            $params = session_get_cookie_params();
            setcookie(session_name(), '', time() - 42000, $params['path'], $params['domain'], $params['secure'], $params['httponly']);
        }
        session_destroy();
        header('Clear-Site-Data: "cookies"');
        dfx_json_out(200, ['ok' => true]);
    }

    // All endpoints below require authenticated session
    dfx_require_auth();

    if ($action === 'get_page' && $method === 'GET') {
        $page = dfx_validate_page_name((string) ($_GET['page'] ?? 'index.html'));
        $fields = dfx_extract_editable_fields($page);
        dfx_json_out(200, [
            'ok' => true,
            'page' => $page,
            'fields' => $fields,
        ]);
    }

    if ($action === 'get_placeholders' && $method === 'GET') {
        $items = [];
        foreach (DFX_ALLOWED_PAGES as $p) {
            foreach (dfx_extract_editable_fields($p) as $f) {
                if ($f['is_placeholder']) {
                    $items[] = [
                        'page' => $p,
                        'id' => $f['id'],
                        'en' => $f['en'],
                        'tr' => $f['tr'],
                    ];
                }
            }
        }
        dfx_json_out(200, ['ok' => true, 'items' => $items]);
    }

    if ($action === 'get_globals' && $method === 'GET') {
        dfx_json_out(200, ['ok' => true, 'globals' => dfx_get_globals()]);
    }

    if ($action === 'save_page' && $method === 'POST') {
        dfx_require_csrf();
        $body = dfx_read_json_body();
        $page = dfx_validate_page_name((string) ($body['page'] ?? ''));
        $edits = isset($body['edits']) && is_array($body['edits']) ? $body['edits'] : [];
        if ($edits === []) {
            dfx_json_out(400, ['ok' => false, 'error' => 'No edits provided.']);
        }
        dfx_save_page_edits($page, $edits, true);
        dfx_json_out(200, [
            'ok' => true,
            'page' => $page,
            'fields' => dfx_extract_editable_fields($page),
        ]);
    }

    if ($action === 'save_globals' && $method === 'POST') {
        dfx_require_csrf();
        $body = dfx_read_json_body();
        $globals = isset($body['globals']) && is_array($body['globals']) ? $body['globals'] : [];
        dfx_apply_globals($globals, true);
        dfx_json_out(200, ['ok' => true, 'globals' => dfx_get_globals()]);
    }

    if ($action === 'change_password' && $method === 'POST') {
        dfx_require_csrf();
        $body = dfx_read_json_body();
        $current = (string) ($body['current_password'] ?? '');
        $newPass = (string) ($body['new_password'] ?? '');
        $confirm = (string) ($body['confirm_password'] ?? '');

        if (!dfx_verify_password($current)) {
            dfx_json_out(400, ['ok' => false, 'error' => 'Current password is incorrect.']);
        }
        if (strlen($newPass) < 8) {
            dfx_json_out(400, ['ok' => false, 'error' => 'New password must be at least 8 characters long.']);
        }
        if (strlen($newPass) > 72) {
            dfx_json_out(400, ['ok' => false, 'error' => 'New password must not exceed 72 bytes (bcrypt limit).']);
        }
        if (!hash_equals($newPass, $confirm)) {
            dfx_json_out(400, ['ok' => false, 'error' => 'New password and confirmation do not match.']);
        }

        dfx_update_password($newPass);
        session_regenerate_id(true);
        $_SESSION['csrf_token'] = bin2hex(random_bytes(32));

        dfx_json_out(200, [
            'ok' => true,
            'csrf_token' => $_SESSION['csrf_token'],
            'message' => 'Admin password updated successfully.',
        ]);
    }

    dfx_json_out(404, ['ok' => false, 'error' => 'Unknown API endpoint.']);
} catch (InvalidArgumentException $e) {
    dfx_json_out(400, ['ok' => false, 'error' => $e->getMessage()]);
} catch (Throwable $e) {
    dfx_json_out(500, ['ok' => false, 'error' => 'Server error while processing request.']);
}
