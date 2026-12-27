# NASDrop

**Paste a share link. Your NAS downloads it, even after you turn your PC off.**

NASDrop is a self-hosted downloader for GoFile, GigaFile, Pixeldrain, 1fichier and more. Files go straight to your server instead of passing through your computer.

**English** · [한국어](docs/README.ko.md)

[![Latest release](https://img.shields.io/github/v/release/littleweirdlab0514-web/NASDROP)](https://github.com/littleweirdlab0514-web/NASDROP/releases/latest)
[![Docker amd64 and arm64](https://img.shields.io/badge/Docker-amd64%20%7C%20arm64-2496ED?logo=docker&logoColor=white)](#quick-start)
[![DSM 7.1 or later](https://img.shields.io/badge/Synology-DSM%207.1%2B-brightgreen)](#synology-package)
[![MIT license](https://img.shields.io/github/license/littleweirdlab0514-web/NASDROP)](LICENSE)

![NASDrop dashboard with a link box and a list of downloads in progress](assets/nasdrop-dashboard.png)

## Why NASDrop

- **Downloads run on the server.** Add a link, close the browser, and check back later.
- **Archives are ready to use.** ZIP, 7z, RAR and TAR files can be extracted automatically, including password-protected and split archives.
- **Long queues look after themselves.** NASDrop waits out provider limits, and you can pause and resume jobs.
- **Only finished files appear in your folder.** Partial files stay hidden until the download has been checked.

The interface is available in English, Korean, Japanese and Chinese.

## Supported services

| Service | Paste a link | With the Chrome extension |
| --- | :---: | :---: |
| GoFile | ✅ | ✅ |
| GigaFile | ✅ | ✅ |
| Pixeldrain | ✅ | ✅ |
| 1fichier | ✅ | – |
| Buzzheavier | ✅ use **Copy download link** | ✅ |
| AkiraBox, VikingFile, Send.now, X-Share, ApexDrive | – | ✅ |

Some services have waits, daily limits or verification steps. See [supported links in detail](docs/SUPPORTED_LINKS.md).

## Quick start

Use Docker Compose on Linux or over SSH on a NAS. Start in an empty directory as the non-root user who should own the files. If a container named `nasdrop` already exists or port `8791` is in use, follow the [Docker guide](docs/DOCKER_INSTALL.md) instead.

```sh
mkdir -p nasdrop/downloads nasdrop/nasdrop-config && cd nasdrop
curl -fsSL -o compose.yaml https://raw.githubusercontent.com/littleweirdlab0514-web/NASDROP/main/docker/compose.release.yaml
printf 'PUID=%s\nPGID=%s\n' "$(id -u)" "$(id -g)" > .env
docker compose up -d
```

1. Open `http://SERVER-IP:8791`.
2. Sign in with ID `nasdrop` and password `nasdrop`. NASDrop makes you change both before anything else works.
3. Paste a link. Files are saved in `nasdrop/downloads`.

Using Synology Container Manager, Windows or macOS? Follow the [Docker installation guide](docs/DOCKER_INSTALL.md) ([한국어](docs/DOCKER_INSTALL.ko.md)). You can also [have an AI assistant install it for you](docs/AI_INSTALL.md).

### Synology package

If you prefer not to use Docker, a native package is available for Intel/AMD (`x86_64`) models running DSM 7.1 or later:

1. Download [nasdrop-0.9.30-5-x86_64.spk](https://github.com/littleweirdlab0514-web/NASDROP/releases/download/v0.9.30-5/nasdrop-0.9.30-5-x86_64.spk), or pick another version on the [releases page](https://github.com/littleweirdlab0514-web/NASDROP/releases).
2. In DSM, open **Package Center > Manual Install** and select the file.
3. Give NASDrop access to a download folder, as shown in the [Synology guide](docs/SYNOLOGY_INSTALL.md).

ARM models should use Docker.

## Chrome extension

The extension sends file links to your running NASDrop server, which downloads the files. Use Chrome 111 or later.

1. Download [NASDrop for Chrome 0.5.16 (ZIP)](https://github.com/littleweirdlab0514-web/NASDROP/releases/download/v0.9.30-5/NASDrop-Chrome-0.5.16.zip) and extract it to a permanent folder. [SHA-256 checksum](https://github.com/littleweirdlab0514-web/NASDROP/releases/download/v0.9.30-5/NASDrop-Chrome-0.5.16.zip.sha256)
2. Open `chrome://extensions` and turn on **Developer mode**.
3. Choose **Load unpacked** and select the extracted folder containing `manifest.json`.
4. Open the extension, enter your NASDrop server URL and sign in with your NASDrop account.
5. Reload any open share page, complete the site's verification if prompted and click its official download button.

It is not in the Chrome Web Store, so updates are manual. See the [extension guide](chrome-extension/README.md) ([한국어](chrome-extension/INSTALL.ko.md)).

## Before you expose it to the internet

NASDrop serves plain HTTP on port `8791`. Do not forward that port directly from your router. Use an HTTPS reverse proxy or a VPN: see [HTTPS on Synology](docs/SYNOLOGY_INSTALL.md#configuring-https-with-dsm-reverse-proxy) and the [security guide](docs/USAGE_AND_SECURITY.md#security-guidelines).

## Documentation

| Topic | Guide |
| --- | --- |
| Docker setup, updates, backup and troubleshooting | [Docker installation](docs/DOCKER_INSTALL.md) |
| Synology package, folder permissions and HTTPS | [Synology installation](docs/SYNOLOGY_INSTALL.md) |
| Rules for each download service | [Supported links](docs/SUPPORTED_LINKS.md) |
| Download modes, languages, security and limits | [Usage and security](docs/USAGE_AND_SECURITY.md) |
| Changes in each version | [Changelog](CHANGELOG.md) |
| Building and testing | [Development](docs/DEVELOPMENT.md) |

## Help and feedback

- **Found a bug or have an idea?** [Open an issue](https://github.com/littleweirdlab0514-web/NASDROP/issues). Remove passwords, tokens and private links first.
- **Found a security problem?** Follow [SECURITY.md](SECURITY.md) instead of opening a public issue.
- **Already use NASDrop on Android?** [Help test the companion app](docs/ANDROID_TEST.md).
- **Find it useful?** Star the repository or [buy me a coffee](https://buymeacoffee.com/littleweirdlab0514).

## Please note

NASDrop is an independent, unofficial project. It is not affiliated with Synology or any supported service, and a service can change in ways that break downloads. NASDrop does not bypass CAPTCHAs, provider limits or account requirements. Only download files you own or are authorized to access.

Released under the [MIT License](LICENSE). Bundled components keep [their own licenses](THIRD_PARTY_NOTICES.md).
