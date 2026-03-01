from dataclasses import dataclass, asdict
from datetime import datetime, UTC
from typing import Any
from uuid import uuid4


@dataclass
class Event:
    event_type: str
    schema_version: str
    run_id: str
    strategy_id: str
    payload: dict[str, Any]
    candidate_id: str | None = None
    correlation_id: str | None = None
    causation_id: str | None = None
    event_id: str = ""
    ts_utc: str = ""

    def serialize(self) -> dict[str, Any]:
        if not self.event_id:
            self.event_id = str(uuid4())
        if not self.ts_utc:
            self.ts_utc = datetime.now(UTC).isoformat()
        if not self.correlation_id:
            self.correlation_id = self.event_id
        return asdict(self)
