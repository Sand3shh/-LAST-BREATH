# Architecture

## Existing game inspection

The supplied file contains the entire browser game: Three.js scene and terrain generation, instanced objects, collision lists, player state and input, resource inventory, crafting, restoration, wildlife, mission state, HUD/panels, map, atmosphere and localStorage save/load. It uses CDN hosted Three.js r128 and no build system. The original source is preserved at the repository root as `last-breath-3d.original.html`.

The player controller is the sole writer of the player position. Animation adjusts limb rotations and does not translate the character. The world update is driven by one `requestAnimationFrame` loop and one clamped delta timestep. Movement is camera-relative and normalizes diagonal input.

## Stabilization changes

- Clear keys and velocity when opening a panel, losing focus, or switching away from the tab.
- Pause on browser blur/hidden state so held input cannot resume unexpectedly.
- Make jump edge-triggered and require a release before another jump.
- Clamp update delta to 50 ms to limit tab-return movement spikes.
- Request pointer lock without also using the first capture click as a tool action.
- Align initial player facing with camera-relative forward movement; support either Shift key.
- Add an F3 diagnostic panel for active keys, velocity, position, grounded state, movement state and timestep.

## Data flow

The client uses localStorage as its always-available save path and optionally sends the same save object to FastAPI. Guest identifiers are generated in the browser. SQLAlchemy stores player profiles, game saves, mission progress and ecosystem snapshots. `DATABASE_URL` selects SQLite or PostgreSQL. Ecosystem input is validated with Pydantic before deterministic advice is returned.

```mermaid
sequenceDiagram
  participant G as Game client
  participant A as FastAPI
  participant D as SQL database
  G->>G: Save to localStorage
  G->>A: Create/reuse anonymous player
  G->>A: PUT current game state
  A->>D: Upsert save JSON
  G->>A: POST ecosystem indicators (optional)
  A->>D: Record ecosystem snapshot
  A-->>G: Structured rule recommendations
```

## Deliberate scope choice

Replacing this working prototype with React, TypeScript and Rapier before fixing its controller would discard inspected gameplay and add migration risk. The current static game and separate API are the stable hackathon deliverable. A future migration can split rendering, state, UI and physics into modules while preserving the acceptance behavior documented above.
