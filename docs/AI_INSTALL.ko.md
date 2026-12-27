# AI와 함께 NASDrop 설치하기

## AI에 복사할 요청문

아래 요청문과 이 문서 전체를 AI에 전달하세요. 대괄호는 아는 항목만 채우세요.

> NASDrop을 Docker Compose로 설치해 줘. 대상은 [NAS 또는 PC], 다운로드 폴더는 [호스트 경로], 접속 범위는 [이 기기만 또는 내부망]이야. 공식 저장소 littleweirdlab0514-web/NASDROP에서 정식 서버 릴리스와 GHCR 이미지를 확인해 줘. 기존 설치, 폴더, 여유 공간, 권한, 포트부터 확인하고 변경 계획을 알려 줘. 기존 설치가 있으면 먼저 멈춰서 이전이나 업데이트 여부를 물어봐. 외부 공개나 자동 업데이트는 켜지 마. 비밀번호는 내가 직접 입력할게. 설치 후 접속 주소, 실제 이미지, 저장 경로와 점검 결과를 알려 줘. 직접 실행할 수 없으면 내 환경에 맞는 명령과 확인 방법을 줘.

## 설치를 수행하는 AI용 절차

### 1. 대상 확인

- 대상 장비에서 `docker version`, `docker compose version`, `docker info --format '{{.OSType}}/{{.Architecture}}'`, `docker ps -a`를 확인한다. 원격 Docker 컨텍스트라면 경로와 포트는 데몬이 있는 호스트 기준이다. Linux 컨테이너 amd64 또는 arm64가 필요하다.
- DSM에서는 패키지 센터의 NASDrop SPK와 Container Manager 프로젝트도 확인한다. 기존 컨테이너, 설정 파일, 사용 중인 포트가 있으면 덮어쓰지 않는다. 작업 중인 다운로드가 있는지 확인한다.
- Linux/DSM에서는 `id 사용자명`으로 실제 서비스 계정의 UID/GID를 확인한다. 두 폴더의 남은 용량과 ACL도 확인한다. 압축 해제에는 추가 공간이 필요하다. 설정 전용 폴더는 다운로드 폴더와 분리한다. 시작 시 NASDrop이 설정 폴더의 소유자와 권한을 바꾼다. 상위 공유 폴더 전체를 연결하거나 재귀적으로 권한을 바꾸지 않는다.

### 2. 정식 이미지 선택

[공식 릴리스](https://github.com/littleweirdlab0514-web/NASDROP/releases)에서 초안과 사전 배포를 제외하고 서버 태그를 고른다. 예를 들어 `v0.9.30-5`의 이미지 번호는 `0.9.30-5`다. 아래는 검증한 예시다. 새 릴리스에서는 모든 버전 표기를 함께 바꾼다.

빈 프로젝트 폴더에서 실행한다. Windows PowerShell에서는 curl 대신 curl.exe를 쓴다. 각 명령이 실패하면 중단한다.

```sh
docker buildx imagetools inspect ghcr.io/littleweirdlab0514-web/nasdrop:0.9.30-5
curl -fsSL https://raw.githubusercontent.com/littleweirdlab0514-web/NASDROP/v0.9.30-5/docker/compose.release.yaml -o compose.yaml
curl -fsSL https://raw.githubusercontent.com/littleweirdlab0514-web/NASDROP/v0.9.30-5/docker/compose.env.example -o .env
```

Buildx가 없으면 아래 pull과 로컬 이미지 아키텍처 검사로 확인한다. 파일 내용을 검토하고 개발용 루트 Compose는 사용하지 않는다. Git 태그에 저장된 템플릿에는 이전 이미지가 남아 있을 수 있다. 번호 이미지와 정식 latest의 다이제스트가 일치하는지 확인한 후 compose.yaml의 image를 아래와 같이 맞춘다. 승격 전이라면 기다리거나 main에 고정된 정식 버전을 사용한다.

```yaml
    image: ghcr.io/littleweirdlab0514-web/nasdrop:0.9.30-5
```

### 3. 저장 경로와 접속 범위 설정

.env 예시의 숫자와 폴더를 대상 장비에 맞춘다. Windows에서는 Docker Desktop이 접근 가능한 경로를 사용한다.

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

같은 PC에서만 열면 127.0.0.1을 유지한다. NAS에 원격 설치할 때는 SSH 터널을 쓰거나 사용자가 허용한 NAS 내부 IP에 바인딩하고 방화벽과 기존 포트 전달 규칙을 확인한다. 8791이 사용 중이면 비어 있는 호스트 포트만 변경한다. NAS 폴더가 /volume2/downloads라면 NASDROP_DOWNLOAD_DIR에 그 경로를 입력하고 앱에서는 /downloads를 사용한다. DSM GUI에서는 위 설정을 반영한 Compose를 Container Manager 프로젝트로 생성한다. CLI로 이미 생성했다면 중복 생성하지 않는다.

### 4. 실행 및 검증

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

첫 명령에서 선택한 이미지가 맞을 때만 진행한다. 1000:1000과 URL은 실제 UID:GID와 바인딩 주소·포트로 바꾼다. healthy가 될 때까지 최대 90초 기다린다. 새 설정이면 configured와 password_change_required가 모두 true여야 한다. 실패 시 `docker compose logs --tail 60 nasdrop`에서 원인을 확인하고 공유 전 토큰, URL 쿼리와 개인 경로를 가린다.

사용자가 직접 웹에서 임시 계정 `nasdrop` / `nasdrop`으로 로그인하고 아이디와 비밀번호(10~128자)를 모두 바꾸게 한다. 채팅으로 암호를 받지 않는다. 이후 사용자가 허용한 작은 파일로 실제 저장 위치를 확인한다. 실행하지 않은 검사는 미확인으로 보고한다.

### 5. 복구와 인계

신규 설치 취소는 방금 만든 프로젝트에서만 `docker compose down`으로 처리한다. 데이터 폴더는 보존한다. 업데이트는 기존 이미지 ID, Compose, .env, 마운트를 기록하고 작업 종료 후 서비스를 중지한 상태에서 /config를 백업한다. 실패하면 기존 이미지와 설정을 복원하고 동일 검사를 반복한다. 기존 계정에서 초기 변경 화면이 다시 뜨면 새 계정을 만들기 전에 /config 연결을 확인한다.

최종 보고에는 서버 주소, 이미지와 CPU, 두 마운트, 여유 공간, 상태 검사, 계정 변경 여부, 남은 작업을 포함한다. [상세 설치 및 복구 안내](DOCKER_INSTALL.ko.md)
