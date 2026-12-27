# Changelog

Changes in each NASDrop version, newest first. Downloads are on the [releases page](https://github.com/littleweirdlab0514-web/NASDROP/releases).

## 0.9.30-5

- Restores browser-assisted VikingFile downloads from the current `vik1ngf1le.online` mirror and recognizes the supported rotating share-domain patterns. Load Chrome companion 0.5.16 from the v0.9.30-5 tagged source for the current mirror.
- Adds destination free-space checks and clearer low-storage errors.
- Adds bounded X-Share retries and browser-assisted reauthentication on compatible clients.
- Fixes GoFile storage-host DNS resolution and ApexDrive delivery-link handling.

## 0.9.29-2

- Keeps separately registered split-archive volumes private until the matching set is ready, then extracts and publishes only the completed result.
- Returns a split set to its dedicated waiting board when 7-Zip asks for another volume and retries automatically after that volume arrives.
- Supports `.7z.001`, `.zip.001`, `.rar.001`, `.z01` plus `.zip`, `.partNN.rar`, and legacy `.rar` plus `.rNN` layouts.
- Adds a custom HTTPS destination for the Synology DSM desktop icon, suitable for Nginx Proxy Manager and other reverse proxies; clearing it restores adaptive hostname/port behavior.
- Shows Buy Me a Coffee's official website button in NASDrop settings.
- Coordinates with Chrome companion 0.5.11, which keeps the 0.5.10 GoFile FIFO and adds compact connected-site guidance plus the same support button.

## 0.9.27-7

- Sends an explicit NASDrop user agent and identity encoding when redeeming the one-time X-Share file URL, matching the already-working public metadata request.
- Keeps X-Share as one pinned HTTPS GET without cookies, Referer, Turnstile data, preflight, redirect, resume, or automatic replay.
- Added direct 1fichier share registration with optional file passwords.
- Added a live local countdown for provider waits and daily limits without repeatedly polling 1fichier.
- Runs 1fichier jobs strictly one at a time from the bottom of the visible queue. The next job starts only after the current owner completes, fails, or is paused.
- Prevents Docker account bootstrap from briefly starting the download dispatcher and pausing the first queued job.
- Adds the authenticated X-Share server handoff used by Chrome 0.5.7.
- Enables the web dashboard to safely stop and delete an active job with one Delete action.
- Verified four real sequential 1fichier downloads, including automatic retry after the daily limit reset and transfer to the following job.
- Publishes one Docker image for `linux/amd64` and `linux/arm64` from the same server/web source as the x86_64 Synology SPK.

## 0.9.26-6

- The DSM icon now opens the normal NASDrop login page. DSM auto-login, its CGI, handoff endpoints, and shared secret are removed.
- A fresh Synology installation starts with temporary `nasdrop` / `nasdrop` credentials, like Docker. Both ID and password must be replaced before downloads or settings are available. Updates preserve existing custom credentials.
- Hardened GoFile's remote helper: injected values are created inside the VM context, string/Wasm code generation stays disabled, the helper process runs with Node's permission model and read access only to its own entry file, and navigator-constructor escape coverage is included.
- Send.now inspection pins each connection to the public IP set that was validated, and the final curl transfer uses a validated `resolve` entry so DNS cannot be re-resolved to a private address between validation and use.
- Docker keeps the same one-time `nasdrop` / `nasdrop` bootstrap login. Both distributions expose only minimal account/status operations until both credentials are replaced, and restore the mandatory-change flag if a legacy untouched default account is found.

## 0.9.25 (test build)

- Added a separate GigaFile download-key field. It is not confused with an archive extraction password. The NAS web portal can send the key when creating a job.
- If a protected GigaFile link was added without a key, the job pauses with a clear `download_key_required` state. Enter the key on that job to resolve and resume it without discarding already verified work. A rejected key is not retried automatically.
- Download keys are excluded from URLs, public job/status responses, logs, and Chrome storage. They are kept only in the job's restricted secret storage while needed and removed after the protected file is resolved.
- Chrome companion 0.5.5 reads only GigaFile's official four-digit key field and official download control after the user's click. It falls back to the site's normal download on older servers. Detection of a real protected link has been verified; a complete key-authenticated NAS transfer remains a target-NAS test gate.

## 0.9.24 (test build)

- Added user-assisted Send.now handoff with Chrome companion 0.5.4. Verification and Continue remain normal site actions; the extension redirects only the Chrome download created by the later final Download button and does not automate or bypass CAPTCHA/Cloudflare. Version 0.5.4 also removes the incorrect assumption that Chrome download events include a tab ID.
- The server accepts changing public HTTPS delivery hosts without a brittle single-CDN allowlist, while rejecting local/private destinations, credentials, fragments, unusual ports, bare share pages, HTML responses, and non-resumable files.
- Send.now jobs use one connection and keep issued URLs private. Synology and Chrome regression suites pass; real provider/NAS verification and Docker synchronization remain release gates.

## 0.9.23

- **Delete now safely stops a running job and automatically removes it afterward when using a compatible client.** You no longer need to pause the job and then press Delete again. The server waits for the worker and file writes to finish before deleting the job's private temporary files and record. Published files and extracted output folders are preserved.
- Pending deletion locks conflicting actions. Cleanup failures preserve the record, and service restarts never replay deletion automatically.
- Requires a client that supports safe stop-and-delete (Android 0.8.16 or later). Updating the SPK alone does not change the Delete button in older clients, the current web dashboard or Chrome companion; they retain the previous strict deletion behavior. Live DSM and updated Android integration verification remains pending.

## 0.9.22

- Removed temporary diagnostic labels from user-facing errors. Clear explanations remain; signed URLs, credentials and remote error contents are never shown.
- VikingFile also accepts signed regional file servers on a single subdomain of `vikingfile.com` (such as `ko.vikingfile.com`), using the provider's `expires`/`md5` URL fields. The observed 6.27 GB sample returned HTTP 200 with byte-range support; full transfer on this newly supported route still requires installation and testing.
- Includes the VikingFile pinned-account bucket compatibility fix and the unique-byte progress accounting fix from 0.9.21, plus bounded AkiraBox transient-transfer recovery from 0.9.20.
- The user confirmed the previously failing VikingFile link works after installing 0.9.21. AkiraBox completed a real NAS download; forced-disconnection recovery has been tested locally, not on the live provider.
- Install the SPK manually. After updating, open Settings and select your download folder again. Browser-assisted downloads still require the user to complete any provider verification and click Download. No Chrome extension update is bundled with this server release.

## 0.9.21 (local test build)

- Fixed progress double-counting while a temporary fragment is copied into a committed part. Progress uses unique byte coverage and excludes response headers and rejected response bodies.
- VikingFile now accepts different bucket names within its observed, pinned R2 account instead of requiring one bucket hostname. Other R2 accounts, nested/lookalike domains, internal addresses and non-HTTPS destinations remain blocked. Signature expiry, redirect bounds and range validation are unchanged.
- Browser-assisted Viking samples of 356 MB and 1.26 GB completed on the user's NAS with 0.9.20. This does not establish large-file compatibility: the newly accepted bucket route still requires testing after installing 0.9.21. User verification and a real Download click remain part of the supported browser flow.

## 0.9.20 (local test build)

- AkiraBox can retry a validated partial transfer up to three times, after 10, 20 and 30 seconds, for selected transient curl transport errors. Every resumed fragment is range-validated before being committed. HTTP rejections, redirects, invalid ranges and local write failures are not automatically retried.
- Browser-handoff failures now distinguish fixed, secret-free inspection reasons (such as an unapproved redirect host or an invalid range response) and numeric transfer diagnostics. A generic transfer failure is no longer presented as proof that a link expired.
- Provider host allowlists, redirect restrictions, single-connection browser transfers and GoFile concurrency remain unchanged. No CAPTCHA or provider access restrictions are bypassed.
- Local regression tests do not establish real-provider compatibility. Full NAS download, stop/resume and DSM update verification remain pending user installation. This build has not been published as a GitHub release.

## 0.9.19 (preview)

- Fixed browser handoff inspection for observed AkiraBox and VikingFile redirect flows. Only explicitly verified provider file hosts are allowed; unrelated R2 tenants, other hosts, credentials, HTTP and unusual ports remain blocked.
- GET-signed links that reject HEAD with HTTP 403 can now be inspected with a bounded range request. Missing HEAD range metadata also triggers a range check. Inspection reads no file body and rejects servers that ignore the range.
- Jobs store the validated final transfer URL privately, including for restart/resume. File transfers still refuse unexpected redirects and use one connection per job.
- Chrome extension 0.4.2 remains compatible; no extension update is required. Obtain a fresh official link and register a new job when testing a previously failed or expired link.
- Local tests reproduce both provider response flows. Full downloads on the user's NAS remain unverified.

## 0.9.18 (local test build)

- Experimental Chrome browser handoff for AkiraBox and VikingFile. Open the original share page, wait for its official download button, and use the compatible NASDrop extension to send that link to the NAS. Pasting a share URL alone is not supported.
- The NAS inspects the direct link without browser cookies and downloads with one connection. Expired, restricted, redirected, or non-resumable links are rejected with a new-link instruction. This does not bypass CAPTCHA, provider restrictions, or IP-bound tokens.
- Signed URLs are kept out of public job metadata. Failed temporary-file cleanup now retains the job record; deleting completed history never deletes published output.
- Local regression tests do not prove provider/NAS compatibility. Real NAS downloads, including whether a provider requires additional normal browser activation, still need user testing. See [the handoff test guide](docs/BROWSER_HANDOFF.md).

## 0.9.17

- Added authenticated per-job extraction options for compatible clients. Check `job_processing_options` in `/api/status` before using the processing endpoint.
- Options can change before disk processing starts, including during downloading. Paused jobs remain paused. Verification, extraction, publication, stopping, and completed states reject changes.
- Password-waiting jobs can retry extraction or publish the retained original archive after integrity verification. Disabling extraction removes only the archive password.
- See [the processing API contract](docs/JOB_PROCESSING_API.md). Live NAS/extension verification remains pending.

## 0.9.16

- The Synology web form now saves GigaFile links immediately as **Checking file information**, then resolves filenames in the background. Multi-file pages become individual download jobs after inspection.
- Pending links keep their destination and extraction options. Inspection errors can be retried; paused inspections cannot launch downloads. After a restart, unfinished inspections are retained as resumable paused jobs.
- Inspection uses the existing scheduler limits, with at most one link inspection at a time. Filename verification remains intact. This changes perceived submission latency, not provider response speed.
- Existing `/api/inspect` clients (including previously installed Android apps and browser extensions) retain their original behavior until updated to use `/api/enqueue` for GigaFile.

## 0.9.15

- Fixed archive password delivery: remove the bare `-p` option and let 7-Zip read the password from stdin. Passwords remain absent from command-line arguments.
- After updating, re-enter the password on an existing password-waiting job. Actual NAS verification is still required.

## 0.9.14

### GoFile connection limit

GoFile now uses up to **2 segments per file** in segmented mode; other providers retain their existing layout. Single-connection mode remains single. Existing 8-segment GoFile downloads retain their saved ranges to protect resume data, but transfer only two segments at a time. This is a per-file limit: enabling simultaneous GoFile jobs increases the total connections. Reducing connections does not immediately lift an existing provider rate limit; the shared HTTP 429 cooldown remains in effect.

See the [GoFile request policy](docs/GOFILE_REQUEST_POLICY.md) before changing provider request handling.

## 0.9.13

- Long multilingual filenames are limited by UTF-8 byte length instead of character count. Names exceeding 240 bytes are shortened with a stable hash while preserving extensions, including `.tar.gz`.
- Temporary segments and assembly files now use only the short job ID, never the original title. Existing named segments are migrated on resume without silently overwriting conflicting files.
- Destination collision names also respect the byte limit. For jobs failed with `File name too long`, install the update and resume the failed job; no NAS files are deleted by the update itself.

## 0.9.12

- Interrupted range responses are validated and checkpointed before resuming. Each job keeps its transfer mode, and tiny files no longer request empty ranges.
- Pause now shows **Stopping** until the worker exits. Resume/delete cannot race the previous worker, and stopped verification cannot publish a completed download.
- Package shutdown stops transfer process groups and interrupts disk processing before saving paused jobs. DSM hardware update/restart verification is still required; power loss and forced termination cannot guarantee a completed checkpoint.
- GoFile file-server HTTP 429 responses now delay queued and running GoFile transfers using a shared cooldown, including `Retry-After`. Other providers remain eligible subject to the normal disk/concurrency limits. Failed transfer requests no longer make eight immediate curl retries; resume retries preserved ranges, while GoFile cooldown retries are scheduled automatically.
- Download-response filename headers are captured from the actual transfer when HEAD discovery fails. Raw cookies and response headers are not kept after processing.
- Password-entry forms and expanded verification details survive list refreshes. An expired session returns to login; malformed non-object JSON requests receive an error.
- Opening DSM through a private address uses the NASDrop HTTP listener. Public domains still preserve the HTTP/HTTPS protocol used to open DSM; HTTP is unencrypted, so use HTTPS through a reverse proxy for untrusted networks.

> [!IMPORTANT]
> Old unfinished `.more` fragments without a validated response range cannot safely be reused and may be downloaded again. Completed valid segments are retained. A locally calculated SHA-256 alone does not prove equality with the provider's original file; comparison requires a provider-supplied checksum.

## 0.9.11

- Distributed sign-in failures now trigger only a five-second global pause after 30 failures in 60 seconds; the existing per-client five-failure/15-minute protection remains unchanged.
- Settings now include an explicit DSM reverse-proxy mode. It trusts the rightmost forwarded client address only from a loopback proxy and applies changes without restarting NASDrop.
- When a loopback proxy sends forwarded headers while the mode is disabled, NASDrop warns in both Settings and the service log that clients share one login-throttle bucket.
- GigaFile pages containing multiple files now queue each original file instead of the provider-generated combined ZIP, and resolve each file's real response name before it enters the queue whenever possible.
- GigaFile markup variations and malformed size metadata now fail safely, while large batches are staggered without an artificial three-file or combined-size limit.
- Provider page and header probes now have bounded timeouts, stalled transfers stop cleanly and can be resumed, and redirects cannot escape to another host or protocol.
- Web responses now include browser security headers, and the temporary inspection cache is bounded to prevent unrestrained memory growth.

## 0.9.10

- Pixeldrain metadata requests now identify the active NASDrop package version instead of the obsolete `NAS Download Portal/0.4.2` value.
- Invalid ID and password rules and login-throttle wait times now have dedicated English, Korean, Japanese, and Chinese error messages.

## 0.9.9

- NASDrop API and saved job failures now carry stable error categories, so English, Japanese, and Chinese users see localized errors instead of Korean-only backend text.
- Historical DSM auto-login account-reset authority was limited to five minutes; this mechanism is removed in 0.9.26-6. The in-memory session registry remains capped at 256 entries.
- Provider downloads now refuse redirects from HTTPS to plain HTTP. 7-Zip archive passwords are supplied through standard input instead of appearing in the process command line.

## 0.9.8

- Public hostnames opened over HTTP now show a clear warning before login and inside the dashboard while preserving certificate-free HTTP access.

## 0.9.7

- Historical DSM icon handoff values were single-use; the handoff mechanism is removed in 0.9.26-6.
- Login handling now rejects malformed request lengths, safely handles non-ASCII login input, bounds stale failure records, and ignores forwarded client addresses unless a local reverse proxy is explicitly trusted.
- API routes now behave consistently when a query string is present, job state files use restricted permissions, extraction has a six-hour safety timeout, and concurrent settings writes are serialized.

## 0.9.6

- Restores Korean CP949, Japanese Shift-JIS, and Chinese GB18030 filenames when legacy ZIP archives omit the UTF-8 filename flag, while preserving UTF-8 names and archive path-safety checks.

## 0.9.5

- Buzzheavier signed direct links copied with **Copy download link** are now accepted by the web portal and Android client.
- Buzzheavier link tokens are removed from the public job source and stored separately with restricted permissions so they do not appear in the job list or `jobs.json`.
- Expired Buzzheavier links now produce a provider-specific message asking for a newly copied link.
- The settings screen now combines parallel-download and per-file transfer controls into one compact half-width card with a single warning and save action.
- The DSM launcher now preserves the protocol used to open DSM, so an HTTP domain opens NASDrop over HTTP instead of forcing HTTPS.

## 0.9.3

- Downloads, segmented-file assembly, verification, and extraction now run inside a hidden `.nasdrop-tmp` workspace. Only the completed file or extracted folder is moved to the selected destination.
- ZIP (including AES-encrypted ZIP), 7z, RAR, and TAR-family archives can be extracted automatically. Extraction can be selected for each job, and an archive password can be entered when adding a job or after NASDrop detects that one is required.
- Disk protection can pause new downloads while verification or extraction is using the disk heavily.
- GigaFile filenames are resolved from the real download metadata so the queue can show the final filename before completion whenever the provider supplies it.
- The DSM launcher is validated during packaging so its desktop label remains `NASDrop`.

> [!NOTE]
> **ALZip EGG archives are not supported for extraction.** If an `.egg` file is downloaded, NASDrop saves it in its original `.egg` form even when extraction was requested. Extract it later with a separate EGG-compatible application.
