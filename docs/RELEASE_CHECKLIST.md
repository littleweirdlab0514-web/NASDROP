# NASDrop 0.9.30 release checklist

## Stable Docker and main synchronization

- Add release notes at the top of `CHANGELOG.md`, newest first. Keep the English and Korean landing pages focused on installation.
- After synchronization, open the SPK links in `README.md` and `docs/README.ko.md`. Check both labels and download URLs against the published asset and compare the build output in `docs/DEVELOPMENT.md`. Check the dedicated Chrome ZIP separately. Only change its link when a new extension package is published.

1. Start the release branch from current main. Keep the previous stable installation pin during candidate testing. Use the new package version in INFO and its base version in Dockerfile, backend and development Compose.
2. Publish the server release as the latest stable GitHub release and complete the existing verified Docker promotion on main. Either order works. Publishing a tag alone never promotes an image.
3. Check **Actions → Sync stable Docker installation**. After both events, the numbered, candidate and latest GHCR digests must match. The workflow merges the tag and updates installation files in one normal push. Existing tags stay immutable.
4. For a conflict, merge the tag into a branch based on main, resolve and review the differences, then merge through a PR. Rerun the sync on main using **Run workflow**. A daily check also reconciles missed events. Never force-push or disable branch protection.

## 0.9.30-5 VikingFile rotating-domain candidate

- [x] Reproduce the supplied `vik1ngf1le.online` share and confirm `vikingfile.com` redirects the same file ID to that mirror.
- [x] Confirm the mirror retains the official Turnstile-gated `#download-link` flow and the same generated-link behavior.
- [x] Recognize only exact `vikingfile`, `vik1ngfile`, or `vik1ngf1le` labels followed by one alphabetic TLD.
- [x] Keep the issued URL and redirect allowlists unchanged; reject nested and unrelated lookalike share hosts.
- [x] Add packaged active-tab injection so later matching mirrors work after the user opens the extension, without permanent all-sites access.
- [x] Add server, provider-adapter, manifest, popup-injection, and negative lookalike tests.

## 0.9.30-4 ApexDrive compatibility candidate

- [x] Confirm the same generated delivery URL is accepted by Chrome and Synology Download Station.
- [x] Prove the complete `verify` value is opaque and not a client-side timestamp or locally parsed signature by receiving HTTP 206 after the observed numeric prefix is in the past.
- [x] Treat the delivery response `Content-Disposition` filename as authoritative instead of requiring equality with the display-only `fn` query value.
- [x] Retain exact host, path and query validation, public-address DNS pinning, response metadata checks, and private in-memory handling of `verify`.
- [x] Complete a live PC Docker inspection and transfer of 10,940,416 bytes, then pause the job without persisting or logging the signed URL.
- [x] Run the ApexDrive Python tests and the complete Chrome JavaScript test suite.

## 0.9.30-3 GoFile DNS compatibility candidate

- [x] Reproduce the supplied share as a valid single-file GoFile response.
- [x] Confirm the assigned `cold1.gofile.io` host fails through the system resolver but resolves through public DNS.
- [x] Restrict DNS-over-HTTPS fallback to syntactically valid GoFile delivery subdomains and public A records.
- [x] Pin the validated address with curl `--resolve` while retaining HTTPS hostname verification.
- [x] Keep the GoFile token helper sandboxed on both Node 20 and current Node releases.
- [x] Verify the supplied share with a successful one-byte HTTP 206 transfer.
- [x] Run the full server suite and related web/GoFile tests.

## 0.9.30-2 storage-capacity candidate

- [x] Expose selected destination filesystem free and total bytes through `/api/status`.
- [x] Reject transfers that cannot safely retain temporary parts and assemble the final file.
- [x] Reserve estimated peak space for older active jobs on the same filesystem.
- [x] Classify preflight and operating-system disk-full failures as `insufficient_storage`.
- [x] Show capacity and localized storage errors in the Synology web UI and Android 0.8.23.
- [x] Run server unit tests, web rendering tests, Android unit tests, lint, and debug assembly.

## 0.9.30-1 X-Share reauthentication candidate

- [x] Retry an interrupted X-Share keyed transfer three times with bounded 10, 20, and 30 second delays.
- [x] Preserve the existing job and enter `reauthentication_required` after retry exhaustion.
- [x] Accept a fresh same-file keyed URL only for the selected waiting job through the capability-gated browser handoff endpoint.
- [x] Keep issued URLs, keys, headers, and cookies out of public job data, persistent browser storage, and logs.
- [x] Coordinate Chrome 0.5.12 and Android 0.8.22 with the additive server capability.
- [ ] Install the candidate SPK on real DSM hardware and verify X-Share retry and reauthentication.

## 0.9.29-2 release

- [x] Keep an unmistakably numbered archive volume private when it is registered by itself.
- [x] Reconcile separately registered volumes only when provider, destination, and filename family match exactly.
- [x] Return the full group to waiting when 7-Zip reports a missing next volume, preserving verified workspaces for an automatic retry when another part arrives.
- [x] Publish one extracted result after the later volume completes; never publish the raw partial archives.
- [x] Show active split sets in a dedicated, localized NASDrop waiting board while ordinary single archives continue to extract immediately.
- [x] Keep Buy Me a Coffee as the only support destination and show its official website button as a full clickable banner in NASDrop settings.
- [x] Let Synology administrators set a complete HTTPS reverse-proxy destination for the DSM icon while preserving the current-hostname and port fallback when the field is empty.
- [x] Reject custom launcher destinations containing plain HTTP, credentials, query strings, fragments, control characters, or ambiguous backslashes.
- [x] Integrate Chrome 0.5.11 with its compact connected-site guidance and bundled official Buy Me a Coffee button.
- [x] Run the coordinated Python and JavaScript/Chrome regression suites and build versioned SPK/ZIP artifacts with SHA-256 files.
- [x] Publish the Synology server and Chrome companion as final GitHub releases.

## 0.9.29-1 split-archive candidate

- [x] Detect complete contiguous `.7z.001`, `.zip.001`, `.rar.001`, `.z01`/`.zip`, `.partNN.rar`, and legacy `.rar`/`.rNN` sets within one inspected multi-file batch.
- [x] Keep every verified volume private until the full set is ready, then run one bounded 7-Zip validation/extraction and publish only the completed output.
- [x] Preserve archive-password retry, restart recovery, collision handling, path validation, cancellation, and group-wide safe deletion.
- [x] Never guess group membership for incomplete or non-contiguous volumes returned in the same inspection batch.

## 0.9.28-3 Buy Me a Coffee candidate

- [x] Replace the GitHub Sponsors destination in the NASDrop settings UI with Buy Me a Coffee in all four translations.
- [x] Replace GitHub Funding's GitHub account entry with the Buy Me a Coffee custom URL and add the same support link to README.
- [x] Run the Python and JavaScript regression suites (Python: 239 passed, 1 skipped; JavaScript: 82 passed).
- [x] Build and validate the versioned Synology SPK.

## 0.9.28-2 VikingFile OVH delivery candidate

- [x] Reproduce the rejected redirect and record only its sanitized OVH host and AWS V4 field structure.
- [x] Accept one OVH bucket label and region only with VikingFile's pinned signing credential and matching AWS V4 scope.
- [x] Reject other credentials, cross-region scopes, non-S3 services, nested/lookalike hosts, malformed signatures, and expired URLs.
- [x] Complete a live metadata/range inspection for the supplied 550,659,711-byte VikingFile object without downloading its body.
- [x] Run the full Python and JavaScript regression suites (Python: 239 passed, 1 skipped; JavaScript: 82 passed).
- [x] Deploy the private amd64 Docker candidate on the 192.168.1.203 test NAS and verify healthy startup plus live VikingFile metadata/range inspection.
- [ ] Complete the real browser-to-NAS VikingFile transfer before promotion.
- [x] Build and validate the versioned Synology SPK.

## 0.9.28-1 GoFile persistent async enqueue candidate

- [x] Accept canonical GoFile shares through `POST /api/enqueue` without making a provider request.
- [x] Advertise `async_enqueue_providers: ["gigafile", "gofile"]` and retain inspect/start compatibility.
- [x] Serialize inspection per provider even when parallel downloads are enabled.
- [x] Preserve failed inspection jobs for retry and release the provider slot for the next queued inspection.
- [x] Apply the shared persisted GoFile cooldown before and during metadata inspection.
- [ ] Build and validate the versioned Synology SPK.
- [ ] Complete a real two-link GoFile queue test before Docker synchronization or release.

## 0.9.27-7 stable release

- [x] Inspect the changed AkiraBox `/&lt;id&gt;/file` page and record its exact official control, new four-field first-party signature, `eeur1.akirabox.com` redirect, and browser-identity requirement.
- [x] Keep AkiraBox's legacy signed-link form while rejecting mixed, duplicate, malformed, expired, overly long-lived, and unknown fields.
- [x] Complete one real browser-to-Docker AkiraBox transfer using the updated Chrome companion before promotion; user confirmed the flow on 2026-09-30.

- [x] Reproduce X-Share public API HTTP 403 with curl's default user agent from the NAS Docker network.
- [x] Confirm the same pinned IPv4 request succeeds with the explicit `NASDrop/0.9.27-6` user agent.
- [x] Add an explicit NASDrop user agent and identity encoding to the one-shot keyed file request without forwarding cookies, Referer, or Turnstile data.
- [x] Build and smoke-test the amd64 Docker image on the 192.168.1.203 test NAS; health, read-only root, no-new-privileges, account bootstrap, and preserved config checks passed.
- [x] Complete one real browser-to-NAS X-Share transfer before promotion; user confirmed the flow on 2026-09-30.
- [x] Publish the signed-checksum Synology SPK and Chrome 0.5.9 companion in the GitHub v0.9.27-7 release.
- [x] Publish the immutable amd64/arm64 candidate in run 36655115146 and promote the exact digest in run 36655501406.

## 0.9.27-6 1fichier daily-limit retry candidate

- [x] Classify the real form-less daily free-download-limit page as a provider wait.
- [x] Persist one 24-hour retry deadline without polling the provider.
- [x] Keep later 1fichier jobs behind the same bottom-first queue owner.
- [x] Prevent Docker account bootstrap from starting a temporary download dispatcher.
- [x] Confirm two real NAS transfers completed before the provider applied its daily limit.
- [x] Recheck the deferred owner after the daily limit resets; Bambu Studio completed at 429,020,440 bytes.
- [x] Confirm the following sequential job started only afterward; win32diskimager completed at 12,567,188 bytes.
- [x] Merge PR #2 and publish GitHub release `v0.9.27-6` with the x86_64 SPK and matching SHA-256.
- [x] Publish the amd64/arm64 candidate image, then promote the exact digest to `0.9.27-6`, `0.9`, and `latest` without rebuilding.

## 0.9.27-5 1fichier sequential retry candidate

- [x] Keep the bottom visible 1fichier job as the sole retry owner.
- [x] Show following jobs as sequentially queued instead of copying the active countdown.
- [x] Add scheduler and public-job regression coverage.
- [x] Verify the preserved four-job queue on PC Docker and the 192.168.1.203 test NAS.
- [x] Verify an already-due persisted queue starts without racing provider initialization.

## 0.9.27-2 X-Share Synology/Chrome candidate

- [x] Observe the official user-click/token/hidden-anchor flow and public metadata response.
- [x] Add authenticated same-file keyed handoff, public metadata-only inspection, private key state, pinned one-GET transfer, secret-free errors, and final response validation.
- [x] Full server/transfer and Chrome regression suites pass; package a versioned SPK and Chrome ZIP.
- [x] User confirms the coordinated candidates complete the real X-Share browser-to-NAS flow.
- [x] After real success, verify the canonical Docker source and automated amd64/arm64 candidate build before promotion.

## 0.9.27-1 1fichier Synology candidate

- [x] Both supplied share links return a name and size through the provider metadata check.
- [x] A separate optional file-password field is stored outside public job state.
- [x] Wait and guest-slot restrictions are respected; free transfers use one job/connection and restart from zero after interruption.
- [x] Python and JavaScript regression suites and SPK packaging checks pass.
- [ ] Install the SPK on DSM and complete one ordinary and one password-protected 1fichier transfer when guest slots are available. Confirm the final filename and SHA-256 publication.
- [ ] After real Synology success, have the Docker maintainer verify canonical-source parity and run amd64/arm64 smoke tests before image promotion.

## 0.9.26 security hardening

- [x] Static DSM launcher files contain no bearer token or reusable credential.
- [x] DSM icon points to the ordinary login page; the package contains no auto-login CGI or handoff endpoints.
- [x] New Synology installs use hashed `nasdrop` / `nasdrop` credentials and require changing both ID and password.
- [x] Existing NASDrop credentials survive an update unchanged; account changes still require the current password.
- [x] GoFile navigator-constructor and Date-constructor escape regressions are blocked.
- [x] GoFile helper runs with Node permission restrictions.
- [x] Send.now inspection and transfer pin the validated public destination address.
- [x] Docker bootstrap remains `nasdrop` / `nasdrop`, is PBKDF2-hashed at rest, and is confined to minimal account/status operations until mandatory replacement.
- [x] `docs/PROVIDER_AND_SECURITY_POLICY.md` records every supported provider's input, transfer limits, failure response, browser responsibilities, and current security boundaries.
- [ ] Install 0.9.26-6 on DSM and verify the icon opens the NASDrop login screen, a fresh install accepts `nasdrop` / `nasdrop` only for changing both credentials, ordinary operations stay blocked until then, and an update preserves existing credentials.
- [ ] Complete one real GoFile and one real Send.now download on DSM.
- [ ] After DSM confirmation, synchronize and smoke-test Docker, then promote the exact candidate digest.

## 0.9.25 GigaFile protected downloads

- [x] Download keys and archive passwords use separate fields and server state.
- [x] Missing or rejected keys pause with `download_key_required` and are never retried automatically.
- [x] The web portal and Chrome 0.5.5 can submit a key without putting it in a URL, log, public job response, or browser storage.
- [x] A paused job can accept a corrected key and resume without deleting verified download work.
- [x] The job secret is removed when it is rejected, no longer needed, or the job is deleted.
- [x] A real protected GigaFile page was detected as requiring a key without exposing the key.
- [ ] Complete a protected GigaFile download on the target NAS using the correct key.
- [ ] Verify wrong-key recovery, service restart, and package update on DSM.

## 0.9.24 Send.now browser handoff

- [x] The extension intercepts only a prepared official final link after user verification.
- [x] CAPTCHA and Cloudflare controls are not automated or bypassed.
- [x] The server rejects private/local destinations and unsafe URL forms while allowing changing public HTTPS delivery hosts.
- [x] Python and Chrome extension regression suites pass together.
- [ ] Complete a real user-assisted Send.now download on the target NAS.
- [ ] After the real flow passes, synchronize Docker and run source-parity and multi-architecture smoke tests.

## 0.9.23 Safe stop-and-delete

- [x] Capability-gated stop-and-delete waits for worker/process completion.
- [x] Completed output is preserved; only the selected private workspace and record are removed.
- [x] Cleanup failure retains the record; restart does not replay destructive requests.
- [ ] Verify the updated Android client and SPK together on DSM, including extraction cancellation.

## 0.9.14 GoFile 연결 제한

- [x] 새 GoFile 분할 작업은 최대 2분할이며 단일 연결 설정은 유지한다.
- [x] 기존 8분할 작업은 범위를 보존하고 두 연결씩 전송하도록 스크립트를 생성한다.
- [x] 2분할 조각 결합 및 일반 파일/압축파일 회귀 테스트를 통과한다.
- [ ] 실제 NAS에서 새 GoFile 작업과 기존 작업 이어받기를 확인한다.
- [ ] 동일 서비스 동시 작업 설정에 따라 전체 연결 수가 증가함을 확인한다.

## 0.9.13 감사 수정 검증

- [ ] 로컬 범위 응답을 강제로 끊고 재개해 원본 바이트와 정확히 일치한다.
- [ ] 검증된 미완료 조각은 재사용하고 I/O 오류 후에도 복구할 수 있다.
- [ ] 응답 범위를 모르는 이전 `.more` 조각 재다운로드 제한을 안내한다.
- [ ] 중지 중인 작업은 재개·삭제할 수 없고 워커 종료 후 일시정지로 전환된다.
- [ ] GoFile 파일 전송의 429가 같은 공급자의 모든 대기 작업을 지연시킨다.
- [ ] 암호 입력 중 목록 조회가 도착해도 입력값·포커스·펼친 검증 정보가 유지된다.
- [ ] 실제 DSM에서 다운로드·검증·압축 해제 도중 패키지 중지 후 자식 프로세스가 남지 않는다.
- [ ] 실제 DSM 업데이트 후 이어받기와 암호 대기 작업 재개를 확인한다.
- [ ] DSM 정적 런처에 토큰이 없고 구형 `launcher.cgi` 및 handoff API로 세션을 얻을 수 없는지 확인한다.

자동 테스트 통과와 DSM 실기기 테스트는 구분해서 기록한다. DSM 아이콘은 일반 로그인 화면으로만 이동한다.

## 공급자 파일명 회귀 방지

- [ ] 웹페이지 표시명이 아니라 최종 `Content-Disposition`의 `filename*` → `filename` 순서로 실제 이름을 선택한다.
- [ ] GigaFile 일본어 치환 안내문 사례에서 일반 MP4가 원래 UTF-8 이름으로 저장된다.
- [ ] 동일 사례의 압축파일이 원래 이름의 폴더로 해제된다.
- [ ] 리디렉션·헤더 없음·악성 경로·동일 이름 충돌 테스트가 통과한다.
- [ ] 응답 헤더와 인증 정보가 작업 폴더·로그·API에 잔류하지 않는다.

세부 규칙은 `docs/PROVIDER_FILENAME_GUIDE.md`를 따른다.

## DSM 런처 이름 회귀 방지

- [ ] 설치 직후 앱을 열기 전에도 아이콘 이름이 `NASDrop`으로 표시된다.
- [ ] `ui/config`의 제목은 고정값 `NASDrop`이며 `nasdrop:title`을 사용하지 않는다.
- [ ] `texts` 경로와 `preloadTexts`에 다국어 설명 키가 설정되어 있다.
- [ ] 최종 SPK 내부 `package.tgz`의 `ui/config`도 빌드 단계에서 검사한다.
- [ ] DSM 새로고침과 새 로그인 세션 후에도 번역 키가 그대로 노출되지 않는다.

세부 규칙은 `docs/DSM_LAUNCHER_GUIDE.md`를 따른다.

## Synology 패키지

- [ ] DSM 7.1 이상 x86_64 NAS에서 수동 설치 성공
- [ ] 대괄호·괄호·공백·한글 파일의 분할 다운로드 진행률이 증가하고 완료 후 결합·검증 상태가 표시됨
- [ ] 패키지 시작 후 포털 접속 성공
- [ ] 기본 공유 폴더 쓰기 성공
- [ ] 새 설치 시 기본 저장 폴더가 비어 있고 폴더 선택 전 다운로드가 차단됨
- [ ] 관리자 계정 설정 및 웹 포털·Android 로그인 성공
- [ ] GigaFile, GoFile, Pixeldrain, Buzzheavier 각각 검사·다운로드 확인
- [ ] Buzzheavier 일반 공유 페이지는 `Copy download link` 안내를 표시하고, 서명된 직접 링크는 파일명·크기를 HEAD로 확인한다.
- [ ] Buzzheavier `v` 토큰이 작업 목록, `jobs.json`, 서비스 로그에 나타나지 않으며 재시작 후 비밀 저장소에서만 복구된다.
- [ ] 만료된 Buzzheavier 링크는 새 직접 링크가 필요하다는 전용 오류를 표시한다.
- [ ] GoFile 429 발생 시 추가 네트워크 요청 없이 대기 상태 표시
- [ ] 패키지 중지·업데이트·제거 동작 확인
- [ ] 영어 기본값과 한국어·일본어·중국어 자동/수동 전환 확인
- [ ] SPK의 INFO·생명주기 스크립트가 LF 줄바꿈인지 확인
- [ ] 모든 생명주기 스크립트와 번들 Node.js·7-Zip에 실행 권한이 있는지 확인

## 보안·안정성 회귀 방지

- [ ] DSM 런처 handoff 엔드포인트가 제거되고 이전 handoff 토큰으로 세션을 얻을 수 없다.
- [ ] 음수·16 KiB 초과 Content-Length 요청은 다운로드 큐에 도달하지 않고 400으로 거부된다.
- [ ] API 경로에 query string이 붙어도 JSON API로 라우팅된다.
- [ ] `X-Forwarded-For`는 기본적으로 무시되며, 명시적으로 신뢰한 로컬 프록시에서만 rightmost 주소를 사용한다.
- [ ] 로그인 실패 기록과 `jobs.json` 권한, 압축 해제 제한시간을 검사한다.
- [ ] 공급자 요청 User-Agent의 NASDrop 버전은 `PACKAGE_VERSION`과 일치한다.
- [ ] 세션 저장소는 256개를 넘지 않고 가장 오래된 세션부터 제거한다.
- [ ] 다운로드 리디렉션은 HTTPS만 허용하며 압축 암호가 7-Zip 프로세스 명령행에 나타나지 않는다.
- [ ] API와 작업 오류 코드가 영어·한국어·일본어·중국어 UI에 모두 매핑된다.
- [ ] ID·비밀번호 형식 오류와 로그인 제한 남은 시간이 4개 언어에서 구체적으로 표시된다.
- [ ] Pixeldrain User-Agent를 포함한 제품 버전 식별자는 `PACKAGE_VERSION`을 사용하며 과거 버전 문자열이 남아 있지 않다.
- [ ] DSM 역방향 프록시 모드는 기본적으로 꺼져 있고, loopback peer의 rightmost `X-Forwarded-For`만 신뢰한다.
- [ ] 프록시 모드가 꺼진 상태에서 loopback 전달 헤더를 받으면 설정 화면과 로그에 공동 로그인 차단 경고가 한 번 표시된다.
- [ ] 프록시 모드 변경은 `config.json`에 저장되고 서비스 재시작 없이 즉시 로그인 차단 버킷에 적용된다.
- [ ] 서로 다른 주소에서 60초 안에 로그인 실패 30회가 누적되면 전체 로그인은 5초만 지연되고, 15분 전역 잠금은 발생하지 않는다.

## 배포 기록

산출물 이름, SHA-256, 빌드 일시와 실기기 테스트 결과를 GitHub 릴리스 노트에 기록합니다. 빌드 성공과 실기기 동작 확인은 별도로 표시합니다.
