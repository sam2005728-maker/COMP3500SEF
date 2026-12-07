<?php
/*
 * This is needed for cookie based authentication to encrypt password in cookie
 */
$cfg['blowfish_secret'] = 'xampp_secure_cookie_secret_key_32_chars'; 

/*
 * Servers configuration
 */
$i = 0;

/*
 * First server (Localhost)
 */
$i++;
$cfg['Servers'][$i]['auth_type'] = 'config';
$cfg['Servers'][$i]['user'] = 'root';
$cfg['Servers'][$i]['password'] = 'root';
$cfg['Servers'][$i]['extension'] = 'mysqli';
$cfg['Servers'][$i]['AllowNoPassword'] = true;
$cfg['Lang'] = '';
$cfg['Servers'][$i]['host'] = '127.0.0.1';
$cfg['Servers'][$i]['connect_type'] = 'tcp';

/*
 * Second server (Aiven MySQL)
 */
$i++;
$cfg['Servers'][$i]['verbose'] = 'Aiven MySQL';
$cfg['Servers'][$i]['host'] = 'mysql-2b496bc1-sam2005728-b913.j.aivencloud.com';
$cfg['Servers'][$i]['port'] = '26349';
$cfg['Servers'][$i]['user'] = 'avnadmin';
$cfg['Servers'][$i]['password'] = 'AVNS_zLB6nh1zwMMpjKTVxHQ';
$cfg['Servers'][$i]['auth_type'] = 'config';
$cfg['Servers'][$i]['ssl'] = true;

?>
