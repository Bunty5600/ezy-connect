import uuid
from datetime import datetime
from sqlalchemy import (
    String,
    Text,
    DateTime,
    Uuid,
    ForeignKey,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.base import Base
class Workspace(Base):
    __tablename__ = "workspaces"

    id: Mapped[uuid.UUID]=mapped_column(
            Uuid(as_uuid=True),
            primary_key=True,
            default=uuid.uuid4,
    )
    name:Mapped[str]=mapped_column(
        String(120),
        nullable=False,
    )
    description:Mapped[str|None]=mapped_column(
        Text,
        nullable=True,
    )
    owner_id: Mapped[uuid.UUID] = mapped_column(
    Uuid(as_uuid=True),
    ForeignKey("users.id", ondelete="RESTRICT"),
    nullable=False,
)
    created_at: Mapped[datetime]=mapped_column(
            DateTime(timezone=True),
            server_default=func.now(),
            nullable=False,
        )
    updated_at: Mapped[datetime]=mapped_column(
                DateTime(timezone=True),
                server_default=func.now(),
                onupdate=func.now(),
                nullable=False,
            )
    owner = relationship("User", back_populates="owned_workspaces")
    members = relationship(
    "WorkspaceMember",
    back_populates="workspace",
    cascade="all, delete-orphan",
)
    projects = relationship(
    "Project",
    back_populates="workspace",
    cascade="all, delete-orphan",
)
    discussions = relationship(
    "Discussion",
    back_populates="workspace",
    cascade="all, delete-orphan",
)
    decisions = relationship(
    "Decision",
    back_populates="workspace",
    cascade="all, delete-orphan",
)
    agents = relationship(
    "Agent",
    back_populates="workspace",
    cascade="all, delete-orphan",
)
    knowledge_documents = relationship(
    "KnowledgeDocument",
    back_populates="workspace",
    cascade="all, delete-orphan",
)
    audit_logs = relationship(
    "AuditLog",
    back_populates="workspace",
)

    def __repr__(self):
        return f"<Workspace(id={self.id}, name={self.name})>"