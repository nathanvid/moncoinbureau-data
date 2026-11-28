<?php
if (!current_user_can('manage_woocommerce')) {
    WP_CLI::error('Exécuter la commande locale avec --user=formateur.');
}
$login = 'api_planb';
$user = get_user_by('login', $login);
if ($user && !in_array('shop_manager', $user->roles, true)) {
    WP_CLI::error('Le compte api_planb a un rôle inattendu.');
}
$uid = $user ? $user->ID : wp_insert_user([
    'user_login' => $login, 'user_email' => 'api.planb@example.com',
    'user_pass' => wp_generate_password(32), 'role' => 'shop_manager', 'display_name' => $login,
]);
if (is_wp_error($uid)) WP_CLI::error($uid->get_error_message());

global $wpdb;
$key = 'ck_' . wc_rand_hash();
$secret = 'cs_' . wc_rand_hash();
$wpdb->suppress_errors(true);
if (!$wpdb->insert($wpdb->prefix . 'woocommerce_api_keys', [
    'user_id' => $uid, 'description' => 'Plan B ' . gmdate('Y-m-d'), 'permissions' => 'read',
    'consumer_key' => wc_api_hash($key), 'consumer_secret' => $secret, 'truncated_key' => substr($key, -7),
])) {
    WP_CLI::error('Création de la clé impossible.');
}
fputcsv(STDOUT, ['login', 'consumer_key', 'consumer_secret']);
fputcsv(STDOUT, [$login, $key, $secret]);
