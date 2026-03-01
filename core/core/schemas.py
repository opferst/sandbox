from datetime import datetime
from pydantic import BaseModel, Field


class RunCreate(BaseModel):
    strategy_id: str
    candidate_id: str | None = None
    mode: str = Field(pattern="^(backtest|paper|tune)$")


class Run(BaseModel):
    id: str
    strategy_id: str
    candidate_id: str | None = None
    mode: str
    status: str
    started_at: datetime
    finished_at: datetime | None = None
    error: str | None = None
