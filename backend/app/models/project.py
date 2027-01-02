import uuid
import enum
from datetime import datetime
from sqlalchemy import(
    String,
    Text,
    DateTime,Uuid,
    ForeignKey,Enum,func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.base import Base
class ProjectStatus(str,enum.Enum):
    PLANNING="planning"
    ACTIVE="active"
    ON_HOLD="on_hold"
    COMPLETED="completed"
    ARCHIVED="archived"
class Project(Base):
    __tablename__="projects"
    id: Mapped[uuid.UUID]=mapped_column(
        Uuid(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
    )
    workspace_id:Mapped[uuid.UUID]=mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("workspaces.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    name:Mapped[str]=mapped_column(
        String(200),
        nullable=False,
    )
    description:Mapped[str|None]=mapped_column(
        Text,
        nullable=True,
    )
    status:Mapped[ProjectStatus]=mapped_column(
        Enum(ProjectStatus,name="project_status"),
        default=ProjectStatus.PLANNING,
        nullable=False,
    )
    start_date:Mapped[datetime | None]=mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )
    due_date:Mapped[datetime | None]=mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )
    created_at:Mapped[datetime]=mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )
    updated_at:Mapped[datetime]=mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )
    workspace=relationship(
        "Workspace",
        back_populates="projects",
    )
    tasks = relationship(
    "Task",
    back_populates="project",
    cascade="all, delete-orphan",
)
    discussions = relationship(
    "Discussion",
    back_populates="project",
)
    decisions = relationship(
    "Decision",
    back_populates="project",
)
   
    def __repr__(self):
        return f"<Project(id={self.id},name={self.name}>)"


    