<?php
declare(strict_types=1);

if (PHP_SAPI !== 'cli') {
    http_response_code(403);
    exit('CLI execution only.');
}

require_once __DIR__ . '/lib.php';

$overrides = dfx_load_overrides();
foreach ($overrides['pages'] as $page => $edits) {
    if (is_string($page) && is_array($edits) && in_array($page, DFX_ALLOWED_PAGES, true)) {
        dfx_save_page_edits($page, $edits, false);
        fwrite(STDOUT, "Re-applied web overrides to {$page}\n");
    }
}
if (!empty($overrides['globals']) && is_array($overrides['globals'])) {
    dfx_apply_globals($overrides['globals'], false);
    fwrite(STDOUT, "Re-applied global channel overrides\n");
}
