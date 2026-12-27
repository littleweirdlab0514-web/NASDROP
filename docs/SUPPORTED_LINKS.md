# Supported links

[Back to the README](../README.md)

## Supported links and rate-limit protection

### Register directly in the NASDrop web portal

| Service | Accepted input | Notes |
| --- | --- | --- |
| GigaFile | Official share link | Multi-file shares and optional download keys of 1–4 characters are supported. |
| GoFile | Official share link | Rate limits trigger a persisted automatic cooldown. |
| Pixeldrain | Official file-share link | NASDrop verifies the provider-reported SHA-256 after download. |
| 1fichier | Official `https://1fichier.com/?<id>` share | Optional file password; provider waits and daily limits are deferred automatically; jobs run sequentially. |
| Buzzheavier | The signed URL produced by **Copy download link** | The ordinary share-page URL is not enough. The Chrome companion can capture the same signed URL, but is optional. |

### Browser-assisted downloads with the Chrome extension

Sign in to your NASDrop server in the [Chrome extension](../chrome-extension/README.md) and reload any open share page. The server must advertise support for the selected service in `browser_handoff_providers`.

| Service | Required user action |
| --- | --- |
| AkiraBox | Open the official page and click its real download control. |
| VikingFile | On a new VikingFile mirror, open the extension once on that tab. Complete verification if prompted and click the official download button. |
| Send.now | Complete provider verification yourself, continue to the final page, and click the actual **Download [size]** button. |
| X-Share | Complete security verification yourself and click the official **Download** button; pasting the share URL directly is unsupported. |
| ApexDrive | Open the official page and click its real download control. |

The extension never copies browser cookies or solves CAPTCHA/provider challenges. TeraBox and PikPak are not supported. Provider-specific input, concurrency, expiry, retry, and security rules are maintained in the [provider and security policy](PROVIDER_AND_SECURITY_POLICY.md).

### X-Share browser-assisted downloads

Open the official `https://x-share.net/s/<id>` share. Complete security verification yourself and click the official **Download** button. The extension passes the resulting same-file keyed address to your NAS before a local copy starts. Unsupported or signed-out companion installations keep the website's ordinary download behavior.

NASDrop retries a failed transfer up to three times, starting from the beginning each time. If the job requires fresh verification after a pause or failed retries, expand the existing job in the extension and choose **Continue on X-Share**. Complete verification on the same share and click **Download** again. This refreshes the existing job on servers that advertise `xshare` in `browser_handoff_refresh_providers`.

### Send.now browser-assisted downloads

Send.now share pages can require Cloudflare or hCaptcha verification, so pasting the page URL directly into NASDrop is not supported. Install or reload the compatible Chrome companion, sign in to your NASDrop server, and then:

1. Open the normal `https://send.now/FILE_ID` or `https://send.now/d/FILE_ID` page in Chrome.
2. Complete any provider verification yourself. NASDrop does not solve, click, or bypass it.
3. On the current `/d/FILE_ID` challenge page, click **CONTINUE** after verification. The extension does not click or intercept it.
4. On the following page, click the actual **Download [size]** button. For up to one minute, the extension looks for a Chrome download matching the Send.now referrer and file URL rules. Start only one Send.now download at a time across all tabs. The extension cancels the matching browser download, removes its Chrome history entry and submits the original share address plus the issued file address to your NASDrop server.
5. NASDrop verifies that the destination is public HTTPS, rejects private/local addresses and unsafe URL forms, confirms a resumable file response, and downloads it with one connection.

Avoid advertisement links and keep the issued direct URL private because it may contain an expiring token. Send.now delivery hosts can change. NASDrop rejects HTTP, credentials, fragments, unusual ports, local/private destinations, HTML responses and files that cannot resume.

### Buzzheavier signed direct links

A normal Buzzheavier share URL such as `https://buzzheavier.com/FILE_ID` opens the provider page; it is not the direct file URL that NASDrop needs. Use the following steps:

1. Open the normal `https://buzzheavier.com/FILE_ID` share page in a regular browser.
2. On the real Buzzheavier file page, select **Copy download link**. Do not copy an advertisement button or the browser address bar URL again.
3. Confirm that the copied address begins with HTTPS, uses a Buzzheavier download host, contains `/d/FILE_ID`, and still includes its complete `?v=...` query value.
4. Paste that copied address into the NASDrop web portal or Android app. You may then choose a destination folder and extraction option normally.
5. Add the job promptly. NASDrop inspects the signed link and the NAS downloads the file directly; the browser or phone does not relay the file data.

The address accepted by NASDrop has a form similar to:

```text
https://DOWNLOAD-SERVER.buzzheavier.com/d/FILE_ID?v=SIGNED_TOKEN
```

For example, submit the copied `https://ts.buzzheavier.com/d/...?...` style address—not the original `https://buzzheavier.com/...` page address. Do not remove or shorten the query string: the complete `v` value is required to authorize the file request.

Verified Buzzheavier responses provide the final filename through `Content-Disposition`, the file size through `Content-Length`, and byte-range support for segmented downloads and resume.

The `v` value is a signed, potentially time-limited token. If NASDrop reports that the link has expired, is unauthorized, or no longer resolves to a file, return to the original share page, select **Copy download link** again, and submit the newly generated address. Repeatedly retrying the expired address will not refresh it.

> [!CAUTION]
> Treat the complete copied URL as private while it remains valid. Do not post it in public issues, screenshots, chat logs, or documentation. When reporting a problem, remove the entire query string or replace the token with `?v=REDACTED`. Keep the original share-page address so you can generate a fresh signed link later.

NASDrop does not automate Buzzheavier's advertisement page or imitate clicks on the provider page. The user obtains the final link in a normal browser, while the NAS performs only the resulting direct file transfer. Only download files that you own or are authorized to access.

When GoFile returns HTTP 429, NASDrop immediately blocks additional GoFile requests and stores the cooldown deadline in persistent state. The cooldown survives service restarts, preventing repeated retries from making an IP restriction worse. Link-inspection logic may require updates when an external service changes its website or API behavior.

### Warning: excessive requests can cause access restrictions

External download services may rate-limit or block the NAS public IP when they receive too many link inspections, download attempts, parallel connections, or rapid retries. This can result in HTTP 429 responses, temporary access restrictions, or a longer IP-based block. NASDrop cannot remove a restriction imposed by an external service.

To reduce the risk:

- Keep parallel downloads from the same service disabled unless they are necessary.
- Do not repeatedly submit the same link or restart NASDrop to bypass a displayed cooldown.
- When NASDrop reports a protection pause, wait until the displayed cooldown has fully expired.
- Avoid testing the same external service simultaneously from multiple tools or devices on the same public IP.
- If access is already restricted, stop all automated requests and allow sufficient time for the external service to release the restriction.

NASDrop processes jobs from the same provider sequentially by default and preserves GoFile cooldown state across service restarts. These protections reduce request volume, but they cannot guarantee that an external service will not apply its own limits.
