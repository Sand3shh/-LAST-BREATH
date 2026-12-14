# LAST BREATH: EARTH'S FINAL ECOSYSTEM

A browser based third person restoration survival game set on Earth in 2085. Explore a damaged landscape, gather supplies, craft restoration equipment, repair a purifier, rescue wildlife, and watch the ecosystem respond to your work.

> Humanity does not survive by conquering nature. Humanity survives by restoring it.

## The problem and the game

Environmental damage is often presented as a distant statistic. Last Breath turns restoration into a hands on loop: soil, water, pollution, vegetation and habitat affect the world and the wildlife that returns. The opening mission asks players to access a research terminal, gather wood, craft a shovel, and plant a first tree.

## Play

Run the static game from this directory (Node.js 20+):

```powershell
npm run dev
```

Open [http://localhost:4173](http://localhost:4173). The browser needs access to the Three.js CDN on first load. You can also host the repository root as a static site on Vercel. No build step is required for the preserved prototype.

### Controls

| Input | Action |
| --- | --- |
| WASD | Move relative to camera |
| Mouse | Look; pointer lock is requested on click |
| Right mouse drag or arrow keys | Accessible camera fallback |
| Space | Jump once per press |
| Shift | Sprint while held |
| E | Interact |
| Left click | Use equipped tool; first click may capture pointer |
| 1–6 | Equip tool |
| I / C / J / M | Inventory / workbench / missions / map |
| Escape | Pause or close panel |
| F3 | Toggle developer movement diagnostics |

New players start at the abandoned research base. Interact with the terminal, collect wood from dead trees, use the workbench, equip the shovel, and plant a seed in open ground. The cache and spring at base provide early supplies.

## Gameplay systems

- Instanced terrain props, a terrain height function, camera follow, collision checks and third person movement.
- Resources, workbench recipes, restoration tools, soil patches, tree planting and growth, water purification, wildlife rescue and shelters.
- Five progressive mission chapters, ecosystem indicators, a world map and local browser saves.
- Restoration changes terrain color, plant cover, water color, atmosphere and wildlife population.
- F3 reveals input, velocity, position, grounded state, movement state and timestep diagnostics.

## Stack and architecture

The inspected project was a complete, self contained Three.js prototype in one HTML file. Keeping it as a directly playable browser game protects its existing systems and avoids a high risk rewrite during stabilization. The gameplay client therefore remains JavaScript and Three.js (r128) rather than being represented as a new React/TypeScript game. A FastAPI service with Pydantic, SQLAlchemy and SQLite/PostgreSQL support is included alongside it.

```mermaid
flowchart LR
  Browser[Three.js game] -->|local save fallback| Local[Browser localStorage]
  Browser -->|optional guest save and ecosystem request| API[FastAPI]
  API --> DB[(SQLite local or PostgreSQL hosted)]
  API --> Rules[Deterministic ecosystem advisor]
  LocalAI[Optional local OpenVINO service] --> Rules
  LocalAI -->|compatible ONNX model configured| OV[OpenVINO CPU inference]
```

See [architecture](docs/ARCHITECTURE.md), [AI integration](docs/AI_INTEGRATION.md), and [performance notes](docs/PERFORMANCE.md).

## Backend setup

Python 3.10+ is recommended. From the repository root:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r backend/requirements.txt
cd backend
uvicorn app.main:app --reload --port 8000
```

The API creates its tables on startup. By default it uses SQLite at `backend/last_breath.db`. Copy `.env.example` to `.env` and configure `DATABASE_URL` for PostgreSQL and `CORS_ORIGINS` for the deployed frontend. The game keeps localStorage saves if the backend is unavailable. For local API persistence, the client tries `http://127.0.0.1:8000`; for a hosted API, set `localStorage.lastbreath_api` to its base URL in the browser console before playing.

Endpoints include health, guest player creation, save/load, mission progress, ecosystem snapshots, and deterministic recommendations. Interactive API docs are at `/docs`.

## AI and Intel technology

The Ecosystem Advisor uses a transparent deterministic fallback to prioritize water repair, soil restoration, pollution cleanup, planting and habitat. Its recovery outlook is labeled a scenario estimate, not an ecological forecast. The backend has a JSON input schema and returns structured recommendations. No trained model or accuracy claim is included.

An optional local service in `ai-service/` uses OpenVINO on CPU when a compatible ONNX model is supplied. Without OpenVINO or a model, it reports that condition and returns deterministic rules. See the model input/output contract and limitations in [AI integration](docs/AI_INTEGRATION.md). The hosted game and backend do not require the local OpenVINO runtime.

## Deploy

- **Frontend:** import the repository into Vercel; the static root is configured by `vercel.json`. Set `localStorage.lastbreath_api` to the deployed backend URL for server saves.
- **Backend:** deploy using `render.yaml`; set `DATABASE_URL` to a Neon PostgreSQL URL and `CORS_ORIGINS` to the exact frontend origin.
- **Database:** SQLAlchemy initializes the current tables at startup. Use a managed PostgreSQL connection string for Neon. There are not yet versioned migrations.
- **Secrets:** do not commit `.env` or database credentials.

## Current limitations

- The original procedural block humanoid remains; a properly licensed rigged explorer and blended animations still need to be added.
- The project is currently a single HTML Three.js client, not a Vite/React/TypeScript/Rapier rewrite. Collision and movement use a single custom controller; this preserves the playable foundation but is not a full physics engine.
- The visible advisor currently uses deterministic client rules. Backend recommendations and guest saves are optional. The local OpenVINO service is a separate demonstrator and is not required for hosted play.
- No compatible ONNX model is bundled. Model scores have no meaning until a model trained for the documented schema is supplied and validated.
- Wildlife and some mission systems are procedural; later chapters are less polished than the opening restoration loop.
- Three.js and the display font load from public CDNs. Offline hosting needs local copies of those assets.
- No Intel or NVIDIA benchmark, deployment success, model accuracy or complete browser acceptance run is claimed here.

## Repository contents

- `index.html` — preserved and stabilized game prototype.
- `last-breath-3d.original.html` — untouched backup of the supplied prototype.
- `backend/` — FastAPI API and SQLAlchemy persistence.
- `ai-service/` — optional local OpenVINO adapter and deterministic fallback.
- `docs/` — architecture, AI, performance and demonstration notes.
