
import enum
import uuid
from datetime import datetime
from typing import Any

from sqlalchemy import (
    DateTime,
    String,
    Text,
    Boolean,
    Uuid,
    ForeignKey,
    Enum,
    JSON,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class AgentType(str, enum.Enum):
    COORDINATOR = "coordinator"
    PLANNING = "planning"
    PROGRESS = "progress"
    KNOWLEDGE = "knowledge"
    IDEATION = "ideation"


class Agent(Base):
    __tablename__ = "agents"

    id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
    )

    workspace_id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("workspaces.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    name: Mapped[str] = mapped_column(
        String(120),
        nullable=False,
    )

    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    agent_type: Mapped[AgentType] = mapped_column(
        Enum(AgentType, name="agent_type"),
        nullable=False,
    )

    configuration: Mapped[dict[str, Any]] = mapped_column(
        JSON,
        default=dict,
        nullable=False,
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        server_default="true",
        nullable=False,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )

    workspace = relationship(
        "Workspace",
        back_populates="agents",
    )

    runs = relationship(
        "AgentRun",
        back_populates="agent",
        cascade="all, delete-orphan",
    )
