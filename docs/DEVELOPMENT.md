# Development

[Back to the README](../README.md)

## Repository layout

- `backend.py`: Authentication, link inspection, and the storage-local download queue
- `gofile_wt.mjs`: Helper for generating GoFile web tokens
- `synology/`: DSM SPK metadata, web UI, lifecycle scripts, and build tools
- `chrome-extension/`: Manifest V3 Chrome extension for sending browser links to NASDrop
- `Dockerfile`, `compose.yaml`, and `docker/`: Portable container image, Compose example, and startup/account utilities
- `config.example.json`: Example package configuration
- `runtime/`: Hashed account credentials, sessions, configuration, logs, and job state; excluded from Git
- `tests/`: Python and Node.js regression tests for providers, packaging, authentication, extraction, and the rendered UI
- `docs/`: Release notes, the consolidated [provider/security policy](PROVIDER_AND_SECURITY_POLICY.md), and focused regression guides
- `assets/`: Documentation screenshots and translated setup guides
- `.github/`: Release and container publishing workflows

## Build from source

Build the SPK with Windows PowerShell and Python 3.11 or later. The build tool packages DSM shell scripts with LF line endings and executable permissions, then validates the resulting archive.

```powershell
.\synology\build-spk.ps1
```

The output is `synology/dist/nasdrop-0.9.30-5-x86_64.spk`. Building from source does not make the package an official Synology Package Center application.

Release validation details are in [docs/RELEASE_CHECKLIST.md](RELEASE_CHECKLIST.md). The consolidated [provider and security policy](PROVIDER_AND_SECURITY_POLICY.md), provider filename handling in [docs/PROVIDER_FILENAME_GUIDE.md](PROVIDER_FILENAME_GUIDE.md), and DSM launcher-title rules in [docs/DSM_LAUNCHER_GUIDE.md](DSM_LAUNCHER_GUIDE.md) are mandatory references for future changes.

## Verification

```powershell
python -m py_compile backend.py
python -m unittest discover -s tests -p "test_*.py"
node --test tests/rendered-html.test.mjs tests/gofile-wt-sandbox.test.mjs
```
