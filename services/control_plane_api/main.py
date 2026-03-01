from datetime import datetime, UTC
from uuid import uuid4
from fastapi import FastAPI, HTTPException, WebSocket
from fastapi.responses import PlainTextResponse
from prometheus_client import generate_latest, CONTENT_TYPE_LATEST
from core.schemas import RunCreate

app = FastAPI(title="Control Plane API")

DB = {
    "runs": {}, "strategies": {}, "candidates": {}, "alerts": {},
    "portfolios": [], "orders": [], "pnl": [], "kill_switch": {"enabled": False},
}
CLIENTS: list[WebSocket] = []


def now() -> datetime:
    return datetime.now(UTC)


async def push_event(message: dict) -> None:
    dead = []
    for ws in CLIENTS:
        try:
            await ws.send_json(message)
        except Exception:
            dead.append(ws)
    for ws in dead:
        CLIENTS.remove(ws)


@app.post("/runs")
async def start_run(req: RunCreate):
    run_id = str(uuid4())
    run = {
        "id": run_id,
        "strategy_id": req.strategy_id,
        "candidate_id": req.candidate_id,
        "mode": req.mode,
        "status": "created",
        "started_at": now().isoformat(),
        "finished_at": None,
        "error": None,
    }
    DB["runs"][run_id] = run
    await push_event({"event_type": "RUN_CREATED", "run_id": run_id})
    return run


@app.get("/runs")
def list_runs():
    return list(DB["runs"].values())


@app.get("/runs/{run_id}")
def get_run(run_id: str):
    if run_id not in DB["runs"]:
        raise HTTPException(404)
    return DB["runs"][run_id]


@app.post("/runs/{run_id}/cancel")
async def cancel_run(run_id: str):
    r = DB["runs"].get(run_id)
    if not r:
        raise HTTPException(404)
    r["status"] = "cancelled"
    r["finished_at"] = now().isoformat()
    await push_event({"event_type": "RUN_CANCELLED", "run_id": run_id})
    return r


@app.get("/strategies")
def get_strategies():
    return list(DB["strategies"].values())


@app.post("/strategies")
def create_strategy(payload: dict):
    sid = str(uuid4())
    payload = {"id": sid, **payload, "created_at": now().isoformat()}
    DB["strategies"][sid] = payload
    return payload


@app.get("/candidates")
def get_candidates():
    return list(DB["candidates"].values())


@app.post("/candidates")
def create_candidate(payload: dict):
    cid = str(uuid4())
    obj = {"id": cid, **payload, "status": "created", "created_at": now().isoformat()}
    DB["candidates"][cid] = obj
    return obj


@app.post("/candidates/{candidate_id}/evaluate")
def eval_candidate(candidate_id: str):
    c = DB["candidates"].get(candidate_id)
    if not c:
        raise HTTPException(404)
    metrics = {"sharpe": 1.1, "max_dd": 0.1, "turnover": 0.6, "risk_violations": 0}
    c["evaluation"] = metrics
    c["passed_gate"] = True
    c["status"] = "evaluated"
    return c


@app.post("/candidates/{candidate_id}/promote")
def promote(candidate_id: str):
    c = DB["candidates"].get(candidate_id)
    if not c:
        raise HTTPException(404)
    if not c.get("passed_gate"):
        raise HTTPException(400, "Gate failed")
    c["status"] = "paper-approved"
    return c


@app.get("/portfolios")
def portfolios(run_id: str):
    return [x for x in DB["portfolios"] if x.get("run_id") == run_id]


@app.get("/orders")
def orders(run_id: str):
    return [x for x in DB["orders"] if x.get("run_id") == run_id]


@app.get("/pnl")
def pnl(run_id: str):
    return [x for x in DB["pnl"] if x.get("run_id") == run_id]


@app.get("/alerts")
def alerts():
    return list(DB["alerts"].values())


@app.post("/alerts/{alert_id}/ack")
def ack(alert_id: str):
    if alert_id not in DB["alerts"]:
        raise HTTPException(404)
    DB["alerts"][alert_id]["acknowledged_at"] = now().isoformat()
    return DB["alerts"][alert_id]


@app.post("/admin/kill-switch")
def kill_switch(payload: dict):
    DB["kill_switch"]["enabled"] = bool(payload.get("enabled", False))
    DB["kill_switch"]["updated_at"] = now().isoformat()
    return DB["kill_switch"]


@app.get("/healthz")
def healthz():
    return {"ok": True}


@app.get("/readyz")
def readyz():
    return {"ready": True}


@app.get("/metrics")
def metrics():
    return PlainTextResponse(generate_latest().decode(), media_type=CONTENT_TYPE_LATEST)


@app.websocket("/ws/events")
async def ws_events(ws: WebSocket):
    await ws.accept()
    CLIENTS.append(ws)
    try:
        while True:
            await ws.receive_text()
    except Exception:
        if ws in CLIENTS:
            CLIENTS.remove(ws)
