"""Run in a clean, disposable main checkout after the GHCR promotion gate."""
from pathlib import Path
import re
import subprocess
import sys

VERSION = r"[0-9]+\.[0-9]+\.[0-9]+-[0-9]+"
IMAGE = "ghcr.io/littleweirdlab0514-web/nasdrop:"
PIN = "docker/compose.release.yaml"
GUIDES = [f"docs/{name}{suffix}.md" for name in ("DOCKER_INSTALL", "AI_INSTALL")
          for suffix in ("", ".ko")]


def git(*args):
    return subprocess.check_output(["git", *args], encoding="utf-8").strip()


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def read(path):
    p = Path(path)
    require(p.resolve() == Path.cwd() / p and p.is_file(), f"Unsafe path: {p}")
    return p.read_text(encoding="utf-8")


def number(version):
    return tuple(map(int, re.split(r"[.-]", version)))


def sync(version):
    require(re.fullmatch(VERSION, version), "Invalid server version")
    require(not git("status", "--porcelain"), "Expected a clean checkout")
    tag = f"refs/tags/v{version}"
    info = "synology/package/INFO"
    expected = f'version="{version}"'
    require(expected in git("show", f"{tag}:{info}").splitlines(), "Tag/INFO mismatch")
    pin = re.escape(IMAGE) + f"({VERSION})"
    current, = re.findall(pin, read(PIN))
    require(number(current) <= number(version), "Refusing to downgrade Docker")
    # A merge preserves main-only work. Never resolve conflicts by overwriting it.
    git("merge", "--no-ff", "--no-commit", tag)
    require(expected in read(info).splitlines(), "Main has a different package version")
    require(not git("diff", "--name-only", tag, "--", "backend.py", "transfer_parts.py",
                    "gofile_wt.mjs", "Dockerfile", "docker/entrypoint.sh", "synology/web"),
            "Main and the release differ in runtime files")
    base = version.split("-")[0]
    require(f"ARG NASDROP_VERSION={base}" in read("Dockerfile").splitlines(),
            "Docker build version mismatch")
    require(f'PACKAGE_VERSION = setting("NAS_PORTAL_VERSION", "{base}")' in read("backend.py"),
            "Backend version mismatch")
    changes = {}
    for path in [PIN, *GUIDES]:
        source = read(path)
        require(re.search(pin, source), f"Missing image in {path}")
        updated = re.sub(pin, IMAGE + version, source)
        updated = re.sub(rf"nasdrop-{VERSION}(?=-(?:amd64|arm64)\.tar)", "nasdrop-" + version, updated)
        if "AI_INSTALL" in path:
            updated = re.sub(rf"/v{VERSION}/docker/", f"/v{version}/docker/", updated)
            updated = re.sub(rf"`(v?){VERSION}`", lambda m: f"`{m[1]}{version}`", updated)
        require(set(re.findall(pin, updated)) == {version}, path)
        if path == PIN:
            require(f"image: {IMAGE}{version}" in updated and "build:" not in updated,
                    "Unexpected release Compose")
        elif "AI_INSTALL" in path:
            require(f"/v{version}/docker/compose.release.yaml" in updated, path)
        else:
            require(f"nasdrop-{version}-amd64.tar" in updated, path)
        changes[path] = updated

    def replace(path, pattern, value):
        text = changes.get(path, read(path))
        text, count = re.subn(pattern, lambda _: value, text, flags=re.M)
        require(count == 1, f"Expected one {pattern} in {path}, found {count}")
        changes[path] = text

    replace("compose.yaml", r'^        NASDROP_VERSION: "[0-9.]+"$',
            f'        NASDROP_VERSION: "{base}"')
    releases = "https://github.com/littleweirdlab0514-web/NASDROP/releases/download"
    spk = f"nasdrop-{version}-x86_64.spk"
    for path in ("README.md", "docs/README.ko.md"):
        # Only server assets follow the server version. Chrome releases are independent.
        replace(path, rf"\[nasdrop-{VERSION}-x86_64\.spk\]\({re.escape(releases)}"
                      rf"/v{VERSION}/nasdrop-{VERSION}-x86_64\.spk\)",
                f"[{spk}]({releases}/v{version}/{spk})")
    replace("docs/DEVELOPMENT.md", rf"synology/dist/nasdrop-{VERSION}-x86_64\.spk",
            f"synology/dist/nasdrop-{version}-x86_64.spk")
    for component, state in (("Docker image", "stable"), ("Synology package", "release")):
        replace("docs/COMPONENT_COMPATIBILITY.md",
                rf"^\| {component} \| {VERSION} (?:candidate|release|stable) \|",
                f"| {component} | {version} {state} |")
    for path, text in changes.items():
        if read(path) != text:
            Path(path).write_text(text, encoding="utf-8")
    git("add", "--", *changes)
    git("diff", "--cached", "--check")
    if git("diff", "--cached", "--name-only") or Path(".git/MERGE_HEAD").exists():
        git("commit", "-m", f"Sync main and Docker installation with v{version}")
    git("merge-base", "--is-ancestor", tag, "HEAD")


if __name__ == "__main__":
    sync(sys.argv[1])
