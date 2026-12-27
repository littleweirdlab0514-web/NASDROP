# NASDrop

**공유 링크만 붙여넣으세요. PC를 꺼도 NAS가 직접 다운로드합니다.**

NASDrop은 GoFile, GigaFile, Pixeldrain, 1fichier 등의 파일을 내 서버로 바로 받아 주는 설치형 다운로더입니다. 파일이 내 PC를 거치지 않습니다.

[English](../README.md) · **한국어**

![링크 입력창과 진행 중인 다운로드 목록이 보이는 NASDrop 화면](../assets/nasdrop-dashboard.png)

## 이런 점이 편합니다

- **다운로드는 서버가 합니다.** 링크를 넣고 브라우저를 닫아도 계속 받습니다.
- **압축까지 풀어 줍니다.** ZIP, 7z, RAR, TAR를 자동으로 풀 수 있고, 암호가 걸린 파일과 분할 압축도 지원합니다.
- **여러 개를 맡겨 둘 수 있습니다.** 사이트의 다운로드 제한은 기다렸다가 이어 가고, 작업을 일시정지하거나 재개할 수 있습니다.
- **완성된 파일만 폴더에 나타납니다.** 받는 중인 파일은 확인이 끝날 때까지 숨겨 둡니다.

화면은 한국어, 영어, 일본어, 중국어를 지원합니다.

## 지원 사이트

| 사이트 | 링크 붙여넣기 | 크롬 확장 사용 |
| --- | :---: | :---: |
| GoFile | ✅ | ✅ |
| GigaFile | ✅ | ✅ |
| Pixeldrain | ✅ | ✅ |
| 1fichier | ✅ | – |
| Buzzheavier | ✅ **Copy download link**로 복사한 주소 | ✅ |
| AkiraBox, VikingFile, Send.now, X-Share, ApexDrive | – | ✅ |

사이트에 따라 대기 시간, 하루 제한, 인증 절차가 있습니다. 자세한 내용은 [지원 링크 안내(영문)](SUPPORTED_LINKS.md)를 참고하세요.

## 빠른 설치

Docker Compose가 설치된 리눅스나 NAS의 SSH에서 다운로드 파일을 소유할 일반 사용자로 빈 폴더에서 실행하세요. 이미 `nasdrop` 컨테이너가 있거나 `8791` 포트를 사용 중이면 [Docker 설치 안내서](DOCKER_INSTALL.ko.md)를 먼저 확인하세요.

```sh
mkdir -p nasdrop/downloads nasdrop/nasdrop-config && cd nasdrop
curl -fsSL -o compose.yaml https://raw.githubusercontent.com/littleweirdlab0514-web/NASDROP/main/docker/compose.release.yaml
printf 'PUID=%s\nPGID=%s\n' "$(id -u)" "$(id -g)" > .env
docker compose up -d
```

1. 브라우저에서 `http://서버IP:8791`을 엽니다.
2. ID `nasdrop`, 비밀번호 `nasdrop`으로 로그인합니다. 둘 다 바꿔야 다른 기능을 쓸 수 있습니다.
3. 링크를 붙여넣습니다. 파일은 `nasdrop/downloads`에 저장됩니다.

시놀로지 Container Manager, Windows, macOS에서는 [Docker 설치 안내서](DOCKER_INSTALL.ko.md)를 따라 하세요. [AI에게 설치를 맡기는 방법](AI_INSTALL.ko.md)도 있습니다.

### 시놀로지 패키지로 설치

Docker를 쓰지 않는다면 DSM 7.1 이상, Intel/AMD(`x86_64`) 모델용 패키지를 설치할 수 있습니다.

1. [nasdrop-0.9.30-5-x86_64.spk](https://github.com/littleweirdlab0514-web/NASDROP/releases/download/v0.9.30-5/nasdrop-0.9.30-5-x86_64.spk)를 받습니다. 다른 버전은 [릴리스 목록](https://github.com/littleweirdlab0514-web/NASDROP/releases)에서 선택하세요.
2. DSM의 **패키지 센터 > 수동 설치**에서 파일을 선택합니다.
3. [시놀로지 안내서(영문)](SYNOLOGY_INSTALL.md)를 보고 다운로드 폴더 권한을 줍니다.

ARM 모델은 Docker로 설치하세요.

## 크롬 확장

확장이 파일 주소를 NASDrop 서버로 보내면 서버가 파일을 내려받습니다. 실행 중인 NASDrop 서버와 Chrome 111 이상이 필요합니다.

1. [NASDrop 크롬 확장 0.5.16 (ZIP)](https://github.com/littleweirdlab0514-web/NASDROP/releases/download/v0.9.30-5/NASDrop-Chrome-0.5.16.zip)을 받아 계속 보관할 폴더에 압축을 풉니다. [SHA-256 체크섬](https://github.com/littleweirdlab0514-web/NASDROP/releases/download/v0.9.30-5/NASDrop-Chrome-0.5.16.zip.sha256)
2. `chrome://extensions`를 열고 **개발자 모드**를 켭니다.
3. **압축해제된 확장 프로그램을 로드합니다**를 누르고 `manifest.json`이 바로 보이는 폴더를 선택합니다.
4. 확장을 열어 NASDrop 서버 주소를 입력하고 NASDrop 계정으로 로그인합니다.
5. 이미 열어 둔 공유 페이지를 새로고침합니다. 사이트에서 인증을 요청하면 직접 마친 뒤 공식 다운로드 버튼을 누릅니다.

크롬 웹 스토어에 등록된 확장이 아니어서 업데이트는 직접 해야 합니다. 자세한 내용은 [확장 설치 안내](../chrome-extension/INSTALL.ko.md)에 있습니다.

## 외부에서 접속하기 전에

NASDrop의 `8791` 포트는 암호화되지 않은 HTTP입니다. 공유기에서 이 포트를 직접 열지 말고 HTTPS 리버스 프록시나 VPN을 사용하세요. [시놀로지 HTTPS 설정(영문)](SYNOLOGY_INSTALL.md#configuring-https-with-dsm-reverse-proxy)과 [Docker 안내서의 외부 접속 보안](DOCKER_INSTALL.ko.md#외부-접속-보안)을 참고하세요.

## 문의와 참여

- **버그 신고와 기능 제안:** [이슈](https://github.com/littleweirdlab0514-web/NASDROP/issues)에 남겨 주세요. 비밀번호, 토큰, 비공개 링크는 지우고 올려 주세요.
- **보안 문제:** 공개 이슈 대신 [SECURITY.md](../SECURITY.md)의 방법으로 알려 주세요.
- **안드로이드 앱 테스트:** [테스터 모집 안내(영문)](ANDROID_TEST.md)를 확인해 주세요.
- **변경 내역:** [Changelog(영문)](../CHANGELOG.md)
- **후원:** 유용했다면 Star를 누르거나 [커피 한 잔](https://buymeacoffee.com/littleweirdlab0514)으로 응원해 주세요.

## 알아두세요

NASDrop은 개인이 만든 비공식 프로젝트이며 시놀로지나 지원 사이트와 관련이 없습니다. 사이트가 바뀌면 다운로드가 안 될 수 있습니다. CAPTCHA, 사이트 제한, 계정 요구사항을 우회하지 않습니다. 본인이 소유하거나 받을 권한이 있는 파일만 다운로드하세요.

[MIT 라이선스](../LICENSE)로 배포하며, 포함된 구성 요소는 [각자의 라이선스](../THIRD_PARTY_NOTICES.md)를 따릅니다.
