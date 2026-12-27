# Install NASDrop with an AI assistant

## Copy this prompt

Give your assistant this document and the prompt below. Fill in only what you know.

> Install NASDrop using Docker Compose on [host] with downloads in [host folder] and access from [this computer only or LAN]. Verify the stable server release and GHCR image from littleweirdlab0514-web/NASDROP. Check existing installations, storage, permissions and ports first. Explain the plan. If already installed, stop and ask about migration or upgrade. Keep public access and automatic updates disabled. I will enter credentials myself. Verify the result and report the URL, actual image and storage paths. If you cannot run commands, give me platform-specific steps and expected results.

## Instructions for the assistant

### 1. Check the target

Run `docker version`, `docker compose version`, `docker info --format '{{.OSType}}/{{.Architecture}}'` and `docker ps -a`. Confirm the Docker context points to the intended Linux container host (amd64 or arm64). Bind paths and ports belong to that host. Check DSM Package Center and Container Manager for existing installations. Preserve existing files, ports and active jobs.

On Linux or DSM, use `id ACCOUNT` to get actual numeric IDs. Check free space and ACLs on both filesystems, allowing space for extraction. Use separate folders. Startup changes the owner and permissions of the configuration directory, so give it a dedicated directory. Never mount a whole parent share as /config or change permissions recursively.

### 2. Choose a stable image

Select a published server tag from [Releases](https://github.com/littleweirdlab0514-web/NASDROP/releases), excluding drafts and prereleases. Remove the leading v for GHCR. Replace the example version consistently for later releases. Start in an empty project directory. Use curl.exe in Windows PowerShell. Stop on any failed command.

```sh
docker buildx imagetools inspect ghcr.io/littleweirdlab0514-web/nasdrop:0.9.30-5
curl -fsSL https://raw.githubusercontent.com/littleweirdlab0514-web/NASDROP/v0.9.30-5/docker/compose.release.yaml -o compose.yaml
curl -fsSL https://raw.githubusercontent.com/littleweirdlab0514-web/NASDROP/v0.9.30-5/docker/compose.env.example -o .env
```

Without Buildx, verify the platform by pulling and inspecting the image locally. Review both files. Avoid the development Compose file at the repository root. A template frozen in a Git tag can still reference the previous image until promotion. Verify the numbered image is available and matches the promoted latest digest before setting the nasdrop service image as shown below. If promotion is pending, wait or use the stable version pinned on main.

```yaml
    image: ghcr.io/littleweirdlab0514-web/nasdrop:0.9.30-5
```

### 3. Customize .env

```dotenv
PUID=1000
PGID=1000
TZ=Asia/Seoul
NASDROP_CONFIG_DIR=./nasdrop-config
NASDROP_DOWNLOAD_DIR=./downloads
NASDROP_BIND_ADDRESS=127.0.0.1
NASDROP_PORT=8791
NASDROP_TRUST_FORWARDED_FOR=false
```

Adjust IDs, timezone and paths. Docker Desktop must have access to both directories. Keep loopback for local use. On a remote NAS use an SSH tunnel or an approved LAN address after checking firewall and port forwarding rules. Change only the host port if occupied. For a host folder such as /volume2/downloads set NASDROP_DOWNLOAD_DIR to that path and select /downloads in the app. DSM users can create one Container Manager project with these values or use the CLI. Avoid creating both.

### 4. Deploy and verify

Check the first command prints exactly the selected image before continuing. Substitute the configured UID:GID and reachable host address and port. Wait up to 90 seconds for healthy status.

```sh
docker compose config --images
docker compose pull
docker compose up -d
docker compose ps
docker inspect nasdrop --format '{{.Config.Image}} {{.State.Health.Status}}'
docker inspect nasdrop --format '{{range .Mounts}}{{println .Source .Destination .RW}}{{end}}'
docker compose exec -T --user 1000:1000 nasdrop sh -c 'id && test -w /config && test -w /downloads && echo writable'
curl -fsS http://127.0.0.1:8791/api/auth/status
```

Fresh installs should report configured and password_change_required as true. On failure inspect `docker compose logs --tail 60 nasdrop` and redact tokens, query strings and personal paths before sharing.

Have the user sign in privately as `nasdrop` / `nasdrop` and replace both the ID and password (10–128 characters). Never request passwords in chat. Verify the host destination with a small authorized download after setup. Report skipped checks explicitly.

### 5. Recovery and handoff

To undo a fresh install run `docker compose down` only in the newly created project and preserve data. For approved upgrades record the old image ID, Compose file, .env and mounts, wait for jobs to finish, stop the service and back up /config. On failure restore the old image and configuration and repeat verification. Unexpected first login after an upgrade requires checking the /config mount before creating an account.

Report URL, image, CPU, both mounts, free space, health, credential change status and remaining steps. See the [full installation and recovery guide](DOCKER_INSTALL.md).
