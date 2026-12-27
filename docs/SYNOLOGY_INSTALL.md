# Synology installation guide

[Back to the README](../README.md)

## Install a prebuilt release

> [!NOTE]
> The SPK is an alternative for Synology DSM. For most setups, [Docker](DOCKER_INSTALL.md) is recommended.

1. Open the [latest GitHub release](https://github.com/littleweirdlab0514-web/NASDROP/releases/latest) and download the `x86_64.spk` asset.
2. In DSM, open **Package Center > Manual Install**.
3. Select the downloaded SPK and review the manual-install warning and license.
4. Complete the installation, then grant the NASDrop package account access to a destination folder as described below.
5. Open NASDrop from its DSM icon or service address. On a **new** installation, sign in with temporary ID `nasdrop` and password `nasdrop`, then change **both** immediately. An update keeps existing custom credentials.

The package supports DSM 7.1 or later on Intel/AMD 64-bit (`x86_64`) Synology NAS models. DSM 7.1 and DSM 7.2 have both been verified on real hardware. ARM models are not supported yet. Because this is not an official Package Center listing, GitHub releases are the only supported distribution channel and updates are installed manually.

NASDrop does not select a default download folder during installation. A download cannot start until a writable destination is selected either as the default destination or for that individual job.

> [!IMPORTANT]
> **After every update, open NASDrop Settings and select the default download folder again before adding new jobs.** Even if the previous path still appears, reselect it once so NASDrop can confirm that the package account still has write permission.

When upgrading from an older release, the former automatically assigned `/volume2/downloads` value is cleared. A different destination that was explicitly selected by the administrator may remain visible, but it should still be selected again after the update as described above.

## Opening NASDrop and setting up client login

- The DSM desktop or Package Center icon is a shortcut to the ordinary NASDrop login page. It does not use your DSM session to sign in.
- DSM auto-login was replaced because its original static launcher token could expose NASDrop access, while the attempted DSM-session replacement failed repeatedly on the tested NAS. A separate NASDrop sign-in now provides one explicit authentication boundary across DSM, direct browsers, and client apps.
- On a new installation, enter the temporary ID `nasdrop` and password `nasdrop`. Only the account form and sign-out are available until you enter the current password `nasdrop` and save a different ID and a new password of 10–128 characters. The temporary password cannot be reused.
- Existing custom credentials are preserved on update. Use those credentials after updating; changing them still requires the current NASDrop password.
- The service address, other browsers, Android app, and Chrome extension use the same NASDrop ID and password. If forgotten, recovery requires a separate administrator-controlled procedure; DSM sign-in does not reset the NASDrop account.
- Passwords are stored only as salted PBKDF2-SHA256 hashes. Successful logins receive a time-limited session token; changing the account credentials revokes existing sessions.
- Five consecutive failed login attempts from the same client IP trigger a 15-minute login block.

## Configuring a download folder

1. In DSM, open **Control Panel > Shared Folder**.
2. Create a shared folder or select an existing one, then click **Edit > Permissions**.
3. Change the permission category to **System internal user**.
4. Find the NASDrop package account, commonly displayed as `sc-nasdownloadportal`, and grant it **Read/Write** permission.
5. Open NASDrop, go to **Settings > Default destination > Change**, and select the writable shared folder.

Folders without package-account permission appear locked or cannot be selected. If an encrypted shared folder is used, mount it before starting NASDrop. You can also leave the default empty and choose a writable destination separately for each download job.

See Synology's official guides for [creating a shared folder](https://kb.synology.com/en-global/DSM/help/DSM/AdminCenter/file_share_create?version=7) and [assigning shared-folder permissions](https://kb.synology.com/en-global/DSM/help/DSM/AdminCenter/file_share_privilege?version=7).

## Configuring HTTPS with DSM Reverse Proxy

NASDrop listens on plain HTTP port `8791` inside the NAS. For internet access, keep that application port private and terminate HTTPS with DSM's built-in reverse proxy.

1. Open **Control Panel > Login Portal > Advanced > Reverse Proxy** and click **Create**.
2. Configure the source:
   - Protocol: `HTTPS`
   - Hostname: your public hostname, such as `nas.example.com`
   - Port: `8443`
3. Configure the destination:
   - Protocol: `HTTP`
   - Hostname: `127.0.0.1`
   - Port: `8791`
4. Save the rule.
5. Open **NASDrop > Settings > Service address**, enable **Use DSM reverse proxy**, confirm that NAS port `8791` is not exposed directly to the internet, and save the connection settings. This separates login throttling by the client address supplied by the local DSM proxy.
6. Open **Control Panel > Security > Certificate > Settings** and assign a valid certificate for the public hostname to the new reverse-proxy service.

### Real-world example from the maintainer's environment

The screenshots below show the configuration currently used in the maintainer's own environment. They are provided as a working reference, not as values that must be copied exactly. Replace the hostname and NAS IP address with the values for your own network.

In this environment, the router forwards external port `8791` to port `8443` on the NAS at `192.168.1.157`. The router is set to `BOTH`; TCP alone is sufficient for NASDrop.

The DSM reverse-proxy rule receives HTTPS on port `8443` and forwards it to the NASDrop HTTP service at `192.168.1.157:8791`.

Select a language to view both configuration screens. The localized copies are visual translations of the same settings; menu wording may differ slightly depending on the router firmware and DSM version.

<details open>
<summary><strong>English</strong></summary>

![Router port forwarding example in English](../assets/router-port-forwarding-example-en.png)

![DSM reverse proxy example in English](../assets/dsm-reverse-proxy-example-en.png)

</details>

<details>
<summary><strong>Korean</strong></summary>

![Router port-forwarding example in Korean](../assets/router-port-forwarding-example.png)

![DSM reverse proxy example in Korean](../assets/dsm-reverse-proxy-example.png)

</details>

<details>
<summary><strong>日本語 (Japanese)</strong></summary>

![日本語のルーターポート転送設定例](../assets/router-port-forwarding-example-ja.png)

![日本語のDSMリバースプロキシ設定例](../assets/dsm-reverse-proxy-example-ja.png)

</details>

<details>
<summary><strong>简体中文 (Simplified Chinese)</strong></summary>

![简体中文路由器端口转发设置示例](../assets/router-port-forwarding-example-zh-cn.png)

![简体中文 DSM 反向代理设置示例](../assets/dsm-reverse-proxy-example-zh-cn.png)

</details>

The actual source hostname has been hidden in the screenshot. Enter your own certificate hostname in that field. A matching wildcard certificate, such as `*.example.com`, can be assigned to the rule. For the destination hostname, either `127.0.0.1` (recommended) or your NAS LAN address can be used.

If the public address must remain `https://nas.example.com:8791`, configure the router to forward external TCP `8791` to NAS TCP `8443`. The complete request path is:

```text
Internet HTTPS :8791 -> router -> NAS HTTPS :8443 -> DSM Reverse Proxy -> HTTP 127.0.0.1:8791
```

If the router uses a different external port, such as `8795`, open **NASDrop > Settings > Service address** and set **DSM icon external port** to the same value. The DSM icon will then open `https://your-public-hostname:8795`, while private LAN launches continue to use the internal NASDrop port `8791`.

If the reverse proxy has its own hostname, open **NASDrop > Settings > Connection path** and enter its complete HTTPS address in **Custom DSM icon URL**, for example `https://nasdrop.example.com/`. The DSM desktop icon will open that address regardless of the hostname used to access DSM. Leave the field blank to keep the adaptive current-hostname and external-port behavior. For safety, the custom destination accepts HTTPS URLs without embedded credentials, query strings, or fragments.

### DSM icon external port setting

The following screenshots show the new port setting in all four supported interface languages. The public hostname is intentionally hidden.

<details open>
<summary><strong>English</strong></summary>

![English DSM icon external port setting](../assets/dsm-icon-port-setting-en.png)

</details>

<details>
<summary><strong>Korean</strong></summary>

![DSM launcher external port settings in Korean](../assets/dsm-icon-port-setting-ko.png)

</details>

<details>
<summary><strong>日本語 (Japanese)</strong></summary>

![日本語 DSM アイコン外部ポート設定](../assets/dsm-icon-port-setting-ja.png)

</details>

<details>
<summary><strong>简体中文 (Simplified Chinese)</strong></summary>

![简体中文 DSM 图标外部端口设置](../assets/dsm-icon-port-setting-zh-cn.png)

</details>

Do not forward any external port directly to NAS port `8791`; that would expose login credentials and portal traffic over unencrypted HTTP.

After saving the configuration, test the exact HTTPS address from outside the local network. A request beginning with `http://` will return `400 Bad Request` because plain HTTP was sent to an HTTPS listener.

When no custom URL is configured, the DSM launcher preserves the protocol used to open DSM. It uses port `8791` for private hosts and the external icon port selected in NASDrop settings for public hostnames. See Synology's official [DSM Reverse Proxy documentation](https://kb.synology.com/en-global/DSM/help/DSM/AdminCenter/system_login_portal_advanced?version=7).

Login throttling uses the direct peer address by default and does not trust `X-Forwarded-For`. Behind DSM Reverse Proxy, enable **Use DSM reverse proxy** under **NASDrop > Settings > Service address**; otherwise every proxied client shares the loopback address and therefore one login-throttle bucket. NASDrop accepts the rightmost forwarded address only from a loopback proxy and records both peer and selected client addresses in its log. Docker users can set `NASDROP_TRUST_FORWARDED_FOR=true` instead. Never enable this mode when untrusted clients can reach NASDrop port `8791` directly.

Five consecutive failures from one client still block that client for 15 minutes. Separately, a distributed burst of 30 failed sign-ins within 60 seconds pauses all new sign-in attempts for only five seconds; it never creates a global 15-minute account lock.
