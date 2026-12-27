# NASDrop component compatibility

NASDrop uses one server implementation across Synology and Docker. Docker is the recommended distribution. The native DSM package uses the same server and web application.

## Current compatibility matrix

| Component | Current line | Server contract |
| --- | --- | --- |
| Docker image | 0.9.30-5 stable | GHCR provides linux/amd64 and linux/arm64 images. Use the numbered tag for reproducible installs. |
| Synology package | 0.9.30-5 release | Alternative x86_64 DSM package from the same server release. |
| Android app | 0.8.23 candidate | Shows server-reported NAS free/total capacity and localized low-space errors while retaining X-Share refresh |
| Chrome extension | 0.5.16 candidate | Supports the current VikingFile mirror and active-tab injection for future branded mirrors without broad permanent site access |

The version numbers document tested combinations. Runtime feature decisions must use `/api/status` capabilities rather than version comparisons.

NASDrop Server 0.9.30-5 accepts VikingFile share hosts only when the entire hostname is one of the exact brand labels `vikingfile`, `vik1ngfile`, or `vik1ngf1le` followed by one ordinary alphabetic TLD. Chrome 0.5.16 includes the observed `vik1ngf1le.online` mirror. For a later matching mirror, opening the extension on that tab uses Chrome's temporary `activeTab` grant to inject the packaged detector into that tab only; no broad permanent host permission is added. Issued URLs and redirects remain confined to the existing VikingFile direct, regional, pinned R2, and signed OVH contracts.

NASDrop Server 0.9.30-4 advertises `apexdrive` in `browser_handoff_providers`. Chrome 0.5.15 captures only the official page's strict `d.linatalksbayou.com/xbox-apex/...` anchor after capability confirmation, validates it twice, and submits the canonical share plus private resolved URL. The public share and delivery UUIDs are independent, the complete `verify` value is opaque and is not parsed as a timestamp or signature, and the delivery response `Content-Disposition` filename is authoritative even when it differs from `fn`. A live PC Docker inspection and 10,940,416-byte transfer passed; the signed URL was absent from persistent configuration, public jobs, and container logs.

NASDrop Server 0.9.29-2 recognizes split-archive volumes discovered in one multi-file share or through separate supported-service links. Matching is limited to the same provider, destination, and exact numbered filename family. A numbered volume remains private while the set is incomplete; if 7-Zip identifies another missing volume, all members return to waiting and extraction retries when that volume arrives. This is automatic server behavior and does not require an Android or Chrome API change.

NASDrop Server 0.9.30-1 adds bounded X-Share recovery. A failed keyed transfer starts from zero and retries three times after 10, 20, and 30 seconds. Exhaustion preserves the existing job as `reauthentication_required`; capability-aware Chrome 0.5.12 and Android 0.8.23 clients use `browser_handoff_refresh_providers: ["xshare"]` and `POST /api/jobs/<id>/browser-handoff` to replace only the private issued URL after a fresh official user click. Older clients keep the original inspect/start fallback.

NASDrop Server 0.9.30-2 reports free and total bytes for the selected destination filesystem. Before a transfer starts, it reserves the remaining transfer bytes, one complete output-file copy, a fixed safety margin, and the same estimate for older active jobs on that filesystem. A failed preflight or operating-system `ENOSPC` condition becomes `insufficient_storage`, so web and Android clients can explain the required user action.

NASDrop Server 0.9.30-3 resolves verified `*.gofile.io` delivery hosts through the system resolver first and Cloudflare DNS-over-HTTPS only when the system resolver fails. It rejects private answers and pins the validated public address in curl while TLS still verifies the original GoFile hostname. The GoFile website-token sandbox also selects the supported Node permission flag for both Docker's Node 20 and newer Node releases.

The same Synology candidate adds an optional `NAS_PORTAL_LAUNCHER_PUBLIC_URL` setting for the DSM desktop icon. It affects only the Synology launcher file and does not change the server API used by Android, Chrome, or Docker clients. An empty value keeps the established adaptive hostname and port behavior.

NASDrop Server 0.9.28-1 adds `async_enqueue_providers: ["gigafile", "gofile"]`. `POST /api/enqueue` now persistently accepts canonical GoFile shares before any provider request, and same-provider metadata inspection runs serially behind the existing shared GoFile cooldown. Existing inspect/start clients remain supported. Chrome 0.5.10 and later may opt into the GoFile path only when this capability is present.

NASDrop Server 0.9.28-3 accepts VikingFile's observed OVH Object Storage redirect without changing the browser handoff API. The server permits one bucket label beneath `<bucket>.s3.<region>.io.cloud.ovh.net` only when the AWS V4 credential, date, hostname region, S3 service, signed headers, payload mode, expiration, and signature shape match VikingFile's pinned delivery contract. Chrome behavior and permissions are unchanged.

NASDrop 0.9.27 adds an optional `source_password` field to the existing inspect/start flow for 1fichier. Older Android/Chrome clients remain compatible because the field is optional; they do not yet collect a 1fichier file password. Web-form use needs no new client capability. Docker real-flow and multi-architecture parity checks passed.

Revision 0.9.27-5 gives the bottom visible 1fichier job exclusive retry ownership. Following 1fichier jobs remain queued without copying its countdown and become eligible one at a time only after the current owner completes, fails, or is paused. The API shape is unchanged, so existing clients remain compatible.

Revision 0.9.27-6 classifies 1fichier's form-less daily free-download-limit page as a 24-hour persisted wait. The API remains unchanged. Four real NAS downloads completed: two before the limit, then the deferred 429,020,440-byte owner and the following 12,567,188-byte job after reset. This verifies both automatic retry and sequential ownership transfer.

Revision 0.9.27-7 fixes X-Share's first real transfer failure. From the NAS Docker network, X-Share's public API returned HTTP 403 to curl's default user agent and HTTP 200 when the explicit NASDrop user agent was supplied. The keyed transfer now supplies that same user agent and identity encoding while preserving the one-shot, pinned-address security boundary.

Chrome 0.5.12 recognizes `reauthentication_required` jobs only when `/api/status.browser_handoff_refresh_providers` explicitly includes `xshare`. The user must expand the job and choose the X-Share refresh action, complete the provider's security check, and click the official Download button. The fresh same-file URL is posted to `/api/jobs/{id}/browser-handoff` for that existing job only. The extension stores only the job ID, canonical public share URL and a short expiration in session storage; it never persists or echoes the keyed URL. Older servers keep the action disabled.

Android 0.8.23 recognizes the same state only when both the status and error code are `reauthentication_required` and the capability explicitly lists `xshare`. Its existing isolated WebView reopens the canonical share page for the user's security check and official Download click, then submits the same-file keyed URL once to the existing job ID. The URL and key are not persisted or included in logs or user-facing errors. It also displays the server's destination capacity fields and localizes `insufficient_storage`; older servers simply show capacity as unavailable. Android implementation review is tracked in [NASDROP-ANDROID PR #1](https://github.com/littleweirdlab0514-web/NASDROP-ANDROID/pull/1).

Revision 0.9.27-2 added `xshare` to `browser_handoff_providers`. Chrome 0.5.9 accepts the existing `{provider, url, resolved_url}` contract, validates a same-file first-party keyed endpoint, and obtains metadata without consuming the key. The transfer uses one full GET without resume or automatic replay. Signed-out, unsupported, and older companion installations leave the provider's normal download intact. The user confirmed the real X-Share NAS flow on 2026-09-30.

The promoted 0.9.30-5 image and latest resolved to the same multi-platform digest sha256:d13534d93f989d5e66d1e77d6794da0a7e8963d6d5792b9a17d8115b65e3ff90 during the installation review. See [candidate build](https://github.com/littleweirdlab0514-web/NASDROP/actions/runs/46007337777) and [promotion](https://github.com/littleweirdlab0514-web/NASDROP/actions/runs/46007806928).

The 0.9.27-7 Docker `candidate`, version, `0.9`, and `latest` tags pointed at promotion time to the verified multi-platform manifest digest `sha256:3c146e31ca803ba98a025b71e693f25bcc0264e91ea8e1e58c6996bd64a17561`. Promotion reused that digest without rebuilding it; candidate run 36655115146 and promotion run 36655501406 passed.

The 0.9.29-2 Docker `candidate`, version, `0.9`, and `latest` tags pointed at promotion time to the verified multi-platform manifest digest `sha256:438d03a802f04c06768a16875e9a82e9ee2c0f1c5b13b4de302735d6a5f8ee16`. The amd64 image passed a fresh Docker Desktop 4.95.0 runtime check, bootstrap-account confinement and persistence checks, mounted-storage and security checks, 36 archive-processing tests, and 56 VikingFile, browser-handoff, reverse-proxy launcher, and 1fichier tests. The manifest also contains the arm64 image. Promotion reused the candidate digest without rebuilding it; candidate run 39094486913 and promotion run 39097067974 passed.

## Ownership model

- `backend.py`, `transfer_parts.py`, `gofile_wt.mjs`, and `synology/web` define canonical server behavior.
- Synology owns DSM packaging, launcher integration, permissions, and update lifecycle.
- Docker owns the entrypoint, UID/GID mapping, mounted storage, health check, and multi-architecture runtime. It must not fork API or provider behavior.
- Docker may carry a container-specific runtime binary only when its architecture and checksum are pinned and its required archive formats are verified during the image build.
- Android and Chrome own presentation and platform integration. They consume the same authenticated API and degrade safely when a capability is absent.

Docker installations may optionally follow the formally promoted `latest` tag with the host-side `nasdrop-update.sh` or `nasdrop-update.ps1` script. The updater does not mount the Docker socket into NASDrop: it pulls only the Compose-managed `nasdrop` service, leaves a current container running without interruption, backs up `/config` before replacement, waits for the existing health check, and restores the retained previous image if the new container is unhealthy. It never copies or deletes `/downloads`, and numbered image tags remain available for explicitly pinned installations.

## Capability rules

1. Add optional behavior to `/api/status` before a client depends on it.
2. Clients treat a missing, false, or malformed capability as unsupported.
3. Clients must not infer support from a semantic-version comparison.
4. Server changes remain backward compatible unless a coordinated major contract change is documented.
5. Signed provider URLs, passwords, cookies, and authorization headers are never exposed through capability data or logs.

Current coordinated capabilities include:

- `password_change_required`: the Docker `nasdrop` / `nasdrop` bootstrap account may authenticate only to read a minimal version/change-required status, read account data, replace its credentials, or log out; downloads, folders, settings, inspection, and job operations return HTTP 403 with this code until both credentials are replaced. A legacy untouched default account keeps the same credentials and has the mandatory-change flag restored.

- `job_safe_delete`: permits `POST /api/jobs/delete` with `stop_active: true`; legacy deletion remains strict.
- `job_processing_options`: permits per-job extraction and password updates.
- `browser_handoff_providers`: lists the exact browser-assisted providers accepted by the server.
- `browser_handoff_refresh_providers`: lists providers that may refresh a `reauthentication_required` existing job through `/api/jobs/{id}/browser-handoff`; Chrome 0.5.12 and Android 0.8.23 currently support only `xshare`.
- `storage_available`, `storage_total_bytes`, `storage_used_bytes`, `storage_free_bytes`, `storage_reserve_bytes`: describe the filesystem holding the selected destination so clients can display its capacity.
- `gigafile_download_key`: permits a client to submit a GigaFile download key when creating a job and to resume a paused `download_key_required` job through the dedicated key endpoint.
- `async_enqueue_providers`: lists providers whose canonical share URLs may be persisted immediately through `POST /api/enqueue` before remote inspection. Chrome 0.5.10 and later use this only when the list explicitly contains `gofile`; other clients and older servers retain inspect/start when the provider is absent.

As decided by the user on 2026-09-26, shared changes are implemented and tested first in the private Docker deployment. Coordinate Chrome changes with its dedicated maintainer and verify the real provider flow there before building the Synology SPK from the same canonical source. Docker must not add a provider-specific fork. Synology still requires separate DSM launcher, permissions, packaging, and update/stop verification; Docker success alone does not close those gates. Preserve accounts, jobs, and mounted storage during test updates.

Creating a normal `v*` server tag builds, smoke-tests, and publishes only an immutable `candidate-<package-version>` Docker manifest. It must not move the version, minor, or `latest` tags. After the user confirms the Synology package on real hardware and the Docker maintainer verifies parity, run the separate `Docker promote candidate` workflow manually. Promotion attaches the version, minor, and `latest` tags to the already-tested candidate digest without rebuilding it.

Android and Chrome must retain the normal inspect/start fallback whenever `async_enqueue_providers` is absent or does not list the requested provider.

## Release gate

For every server release:

1. Update the package, backend, Dockerfile, and Compose versions together.
2. Run the full Python and JavaScript regression suites.
3. Build the SPK and inspect its packaged files.
4. Build Docker for `linux/amd64` and `linux/arm64`.
5. Compare hashes of the canonical core and web files with the files embedded in the Docker smoke image.
6. Run Docker authentication, storage, provider, archive, safe-delete, restart, and shutdown smoke tests.
7. Run Android and Chrome contract tests against present and absent capabilities.
8. Update this matrix and publish English release notes describing client requirements and fallbacks.

Do not publish a Docker image from manually copied or modified server sources. The release workflow must build from the same Git commit as the Synology package.
