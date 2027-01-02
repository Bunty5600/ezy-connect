import uuid
from datetime import datetime
from sqlalchemy import(
    String,
    Boolean,
    DateTime,Uuid,func,text,
)
from sqlalchemy.orm import Mapped , mapped_column,relationship
from app.db.base import Base
class User(Base):
    __tablename__ ="users"
    id: Mapped[uuid.UUID]=mapped_column(
        Uuid(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
    )
    email:Mapped[str] = mapped_column(
        String(255),
        unique=True,
        nullable=False,
    )
    username: Mapped[str]=mapped_column(
        String(50),
        unique=True,
        nullable=False,
    )
    full_name: Mapped[str | None] = mapped_column(
        String(120),
        nullable=True,
    )
    hashed_password: Mapped[str]=mapped_column(
        String(255),
        default=True,
        server_default=text("true"),
        nullable=False,
    )
    is_verified: Mapped[bool]=mapped_column(
        Boolean,
        default=False,
        server_default=text("false"),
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
    def __repr__(self):

        return f"<User(id={self.id}, email={self.email})>"
 
    # Workspace relationships
    owned_workspaces = relationship(
        "Workspace",
        back_populates="owner",
    )

    memberships = relationship(
        "WorkspaceMember",
        back_populates="user",
        cascade="all, delete-orphan",
    )

    # Task relationships
    created_tasks = relationship(
        "Task",
        foreign_keys="Task.created_by",
        back_populates="creator",
    )

    assigned_tasks = relationship(
        "Task",
        foreign_keys="Task.assigned_to",
        back_populates="assignee",
    )

    # Discussion relationships
    created_discussions = relationship(
        "Discussion",
        back_populates="creator",
    )

    sent_discussion_messages = relationship(
        "DiscussionMessage",
        back_populates="sender",
    )

    # Decision relationships
    created_decisions = relationship(
        "Decision",
        back_populates="creator",
    )

    # Agent relationships
    triggered_agent_runs = relationship(
        "AgentRun",
        back_populates="user",
    )

    # Knowledge relationships
    uploaded_documents = relationship(
        "KnowledgeDocument",
        back_populates="uploader",
    )

    # Audit relationships
    audit_logs = relationship(
        "AuditLog",
        back_populates="user",
    )
