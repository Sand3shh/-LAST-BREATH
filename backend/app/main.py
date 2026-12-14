import os
from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from .database import Base, SessionLocal, engine
from .models import Player, GameSave, EcosystemSnapshot, MissionProgress
from .schemas import PlayerIn, SaveIn, EcosystemState, MissionIn
from .ai.ecosystem_engine import recommendations

Base.metadata.create_all(bind=engine)
app = FastAPI(title="Last Breath API", version="1.0.0")
origins = [x.strip() for x in os.getenv("CORS_ORIGINS", "*").split(",") if x.strip()]
app.add_middleware(CORSMiddleware, allow_origins=origins, allow_methods=["GET", "POST", "PUT"], allow_headers=["*"])

def db_session():
    db = SessionLocal()
    try: yield db
    finally: db.close()

def require_player(db: Session, player_id: str):
    player = db.get(Player, player_id)
    if not player: raise HTTPException(404, "Player profile not found")
    return player

@app.get("/api/health")
def health(): return {"status": "ok", "database": "configured"}

@app.post("/api/players", status_code=201)
def create_player(body: PlayerIn, db: Session = Depends(db_session)):
    player = db.get(Player, body.player_id)
    if player: return {"player_id": player.id, "created": False}
    player = Player(id=body.player_id); db.add(player); db.commit()
    return {"player_id": player.id, "created": True}

@app.put("/api/players/{player_id}/save")
def save_game(player_id: str, body: SaveIn, db: Session = Depends(db_session)):
    require_player(db, player_id)
    row = db.get(GameSave, player_id)
    if row: row.state = body.state
    else: db.add(GameSave(player_id=player_id, state=body.state))
    db.commit(); return {"saved": True}

@app.get("/api/players/{player_id}/save")
def load_game(player_id: str, db: Session = Depends(db_session)):
    require_player(db, player_id); row = db.get(GameSave, player_id)
    return {"state": row.state if row else None}

@app.put("/api/players/{player_id}/missions")
def update_missions(player_id: str, body: MissionIn, db: Session = Depends(db_session)):
    require_player(db, player_id); row = db.get(MissionProgress, player_id)
    if row: row.progress = body.progress
    else: db.add(MissionProgress(player_id=player_id, progress=body.progress))
    db.commit(); return {"saved": True}

@app.post("/api/players/{player_id}/ecosystem")
def submit_ecosystem(player_id: str, body: EcosystemState, db: Session = Depends(db_session)):
    require_player(db, player_id); db.add(EcosystemSnapshot(player_id=player_id, state=body.model_dump())); db.commit()
    return recommendations(body)

@app.get("/api/players/{player_id}/missions")
def get_missions(player_id: str, db: Session = Depends(db_session)):
    require_player(db, player_id); row = db.get(MissionProgress, player_id)
    return {"progress": row.progress if row else {}}

@app.get("/api/players/{player_id}/ecosystem/latest")
def latest_ecosystem(player_id: str, db: Session = Depends(db_session)):
    require_player(db, player_id)
    row = db.query(EcosystemSnapshot).filter_by(player_id=player_id).order_by(EcosystemSnapshot.id.desc()).first()
    return {"state": row.state if row else None}

@app.post("/api/ai/recommendations")
def ai_recommendations(body: EcosystemState): return recommendations(body)
