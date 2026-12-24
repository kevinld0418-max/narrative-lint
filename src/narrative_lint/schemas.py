from enum import Enum
from pydantic import BaseModel, Field


class LifeStatus(str, Enum):
    ALIVE = "alive"
    DECEASED = "deceased"
    MISSING = "missing"
    UNKNOWN = "unknown"


class Severity(str, Enum):
    ERROR = "error"
    WARNING = "warning"


class CharacterSnapshot(BaseModel):
    name: str
    chapter: int
    status: LifeStatus = LifeStatus.ALIVE
    location: str | None = None
    attributes: dict[str, str] = Field(default_factory=dict)


class NarrativeEvent(BaseModel):
    chapter: int
    line_number: int
    actor: str
    action_type: str
    target_location: str | None = None
    raw_excerpt: str


class LintIssue(BaseModel):
    rule_id: str
    severity: Severity
    chapter: int
    line_number: int
    actor: str
    message: str
    evidence: str
