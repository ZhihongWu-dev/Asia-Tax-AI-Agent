# apps

The web product: the host that runs on this machine and the chat page it serves. The design of the host is
`agent/orchestration_cli_spec.md` §8 (Web host); the API table and the run commands are in the root `README.md`.

| Folder | What it is |
|---|---|
| `api/` | The web host (FastAPI, one local user, bound to 127.0.0.1): `server.py` (the routes, the front agent's turns, the orchestrator launch), `feed.py` (an agent's event stream read into what the page shows), `atlas.py` (the tax graph pages: the library's jurisdictions, one page each, the glossary), `locales/` (the atlas pages' display strings in other languages, one JSON file each), `test_server.py` (its checks) |
| `web/` | The chat page (React + Vite, TypeScript): `src/` (the app, `components/`, `hooks/`, `locales/`), `public/` (brand icons, `THIRD_PARTY_NOTICES.txt`), `package.json` and `package-lock.json`. `npm run build` writes `web/dist/`, which the host serves; `dist/` and `node_modules/` are not in git |

Cloud deployment and sign-in or registration are no longer maintained (the owner, 2026-12-25): their code stays in
place and is not fixed.

## Run

```
cd apps/web && npm ci && npm run build
C:/Coding/Anaconda/envs/tax/python.exe apps/api/server.py      # then open http://127.0.0.1:8000
```

## Checks

```
python apps/api/test_server.py                # no model is called, no case is written
cd apps/web && npm ci && npm run build
```
