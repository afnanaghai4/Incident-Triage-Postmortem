import uuid
from datetime import datetime
from enum import Enum

from sqlalchemy import DateTime, ForeignKey, Index, Integer, String, Text, func
from sqlalchemy import Enum as SqlEnum
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class AnalysisRunStatus(str, Enum):
    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"


class Event(Base):
    __tablename__ = "events"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
    )

    incident_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("incidents.id", ondelete="CASCADE"),
        nullable=False,
    )

    input_id: Mapped[uuid.UUID | None] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("incident_inputs.id", ondelete="SET NULL"),
        nullable=True,
    )

    timestamp: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )

    source_type: Mapped[str] = mapped_column(String(50), nullable=False)

    service: Mapped[str | None] = mapped_column(String(120), nullable=True)

    component: Mapped[str | None] = mapped_column(String(120), nullable=True)

    severity: Mapped[str | None] = mapped_column(String(50), nullable=True)

    message: Mapped[str] = mapped_column(Text, nullable=False)

    evidence_text: Mapped[str] = mapped_column(Text, nullable=False)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )

    incident = relationship("Incident")

    input = relationship("IncidentInput")

    __table_args__ = (
        Index("ix_events_incident_id", "incident_id"),
        Index("ix_events_timestamp", "timestamp"),
        Index("ix_events_source_type", "source_type"),
        Index("ix_events_severity", "severity"),
    )


class AnalysisRun(Base):
    __tablename__ = "analysis_runs"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
    )

    incident_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("incidents.id", ondelete="CASCADE"),
        nullable=False,
    )

    status: Mapped[AnalysisRunStatus] = mapped_column(
        SqlEnum(AnalysisRunStatus, name="analysis_run_status"),
        nullable=False,
        default=AnalysisRunStatus.PENDING,
    )

    started_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )

    finished_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )

    error_code: Mapped[str | None] = mapped_column(String(80), nullable=True)

    error_summary: Mapped[str | None] = mapped_column(Text, nullable=True)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )

    incident = relationship("Incident")

    __table_args__ = (
        Index("ix_analysis_runs_incident_id", "incident_id"),
        Index("ix_analysis_runs_status", "status"),
        Index("ix_analysis_runs_created_at", "created_at"),
    )

class AnalysisResult(Base):
    __tablename__ = "analysis_results"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
    )

    analysis_run_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("analysis_runs.id", ondelete="CASCADE"),
        nullable=False,
        unique=True,
    )

    incident_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("incidents.id", ondelete="CASCADE"),
        nullable=False,
    )

    summary: Mapped[str] = mapped_column(Text, nullable=False)

    severity: Mapped[str | None] = mapped_column(String(50), nullable=True)

    affected_components: Mapped[dict] = mapped_column(JSONB, nullable=False)

    timeline: Mapped[dict] = mapped_column(JSONB, nullable=False)

    root_cause_hypotheses: Mapped[dict] = mapped_column(JSONB, nullable=False)

    recommended_actions: Mapped[dict] = mapped_column(JSONB, nullable=False)

    postmortem: Mapped[dict] = mapped_column(JSONB, nullable=False)

    evidence_check: Mapped[dict] = mapped_column(JSONB, nullable=False)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )

    analysis_run = relationship("AnalysisRun")

    incident = relationship("Incident")

    __table_args__ = (
        Index("ix_analysis_results_analysis_run_id", "analysis_run_id"),
        Index("ix_analysis_results_incident_id", "incident_id"),
    )


class RunTraceStatus(str, Enum):
    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    SKIPPED = "skipped"


class RunTrace(Base):
    __tablename__ = "run_traces"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
    )

    analysis_run_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("analysis_runs.id", ondelete="CASCADE"),
        nullable=False,
    )

    node_name: Mapped[str] = mapped_column(String(120), nullable=False)

    status: Mapped[RunTraceStatus] = mapped_column(
        SqlEnum(RunTraceStatus, name="run_trace_status"),
        nullable=False,
        default=RunTraceStatus.PENDING,
    )

    started_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )

    finished_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )

    duration_ms: Mapped[int | None] = mapped_column(Integer, nullable=True)

    error_summary: Mapped[str | None] = mapped_column(Text, nullable=True)

    input_preview: Mapped[str | None] = mapped_column(Text, nullable=True)

    output_preview: Mapped[str | None] = mapped_column(Text, nullable=True)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )

    analysis_run = relationship("AnalysisRun")

    __table_args__ = (
        Index("ix_run_traces_analysis_run_id", "analysis_run_id"),
        Index("ix_run_traces_node_name", "node_name"),
        Index("ix_run_traces_status", "status"),
    )
