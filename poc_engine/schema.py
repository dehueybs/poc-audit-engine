from __future__ import annotations

from typing import Any, Dict, List, Literal, Optional

from pydantic import BaseModel, Field


WorkstreamType = Literal[
    "docs_research_governance",
    "code",
    "design_product",
]


class Artefact(BaseModel):
    artefact_id: str
    kind: Literal["text", "link", "file", "commit", "pr", "issue", "other"] = "other"
    title: str
    uri: Optional[str] = None
    content: Optional[str] = None
    notes: Optional[str] = None


class Mandate(BaseModel):
    mandate_id: str
    workstream_type: WorkstreamType
    title: str

    objectives: List[str] = Field(default_factory=list)
    scope_in: List[str] = Field(default_factory=list)
    scope_out: List[str] = Field(default_factory=list)
    acceptance_criteria: List[str] = Field(default_factory=list)

    estimated_effort_hours: Optional[float] = None
    requested_payout_usd: Optional[float] = None


class Submission(BaseModel):
    submission_id: str
    claimant: str
    mandate: Mandate

    artefacts: List[Artefact] = Field(default_factory=list)
    self_reported: Dict[str, Any] = Field(default_factory=dict)


class EvidenceReport(BaseModel):
    submission_id: str
    mandate_id: str
    workstream_type: WorkstreamType

    artefact_count: int
    has_links: bool
    has_substantive_text: bool
    text_char_count: int

    objectives_covered: int
    acceptance_covered: int

    notes: List[str] = Field(default_factory=list)
    artefact_index: List[Dict[str, Any]] = Field(default_factory=list)
