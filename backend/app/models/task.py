import uuid
import enum
from datetime import datetime
from sqlalchemy import(
    String,Text,DateTime,Uuid,ForeignKey,Enum,func,
)
from sqlalchemy.orm import Mapped,mapped_column,relationship
from app.db.base import Base
class TaskStatus(str,enum.Enum):
    TODO="todo"
    IN_PROGRESS="in_progress"
    REVIEW="review"
    COMPLETED="completed"
    CANCELLED="cancelled"
class TaskPriority(str,enum.Enum):
    LOW="low"
    MEDIUM="medium"
    HIGH="high"
    URGENT="urgent"
class Task(Base):
    __tablename__="tasks"
    id:Mapped[uuid.UUID]=mapped_column(
        Uuid(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
    )
    project_id:Mapped[uuid.UUID]=mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("projects.id",ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    created_by:Mapped[uuid.UUID]=mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("users.id",ondelete="RESTRICT"),
        nullable=False,
        index=True,
    )
    assigned_to:Mapped[uuid.UUID]=mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("users.id",ondelete="SET NULL"),
        nullable=True,
        index=True,
    )
    title:Mapped[str]=mapped_column(
        String(200),
        nullable=False,
    )
    description:Mapped[str|None]=mapped_column(
        Text,
        nullable=True,
    )
    status:Mapped[TaskStatus]=mapped_column(
        Enum(TaskStatus,name="task_status"),
        default=TaskStatus.TODO,
        nullable=False,
    )
    priority:Mapped[TaskPriority]=mapped_column(
        Enum(TaskPriority,name="task_priority"),
        default=TaskPriority.MEDIUM,
        nullable=False,
    )
    due_date:Mapped[datetime | None]=mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )
    completed_at:Mapped[datetime |None]=mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )
    created_at:Mapped[datetime]=mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )
    updated_at:Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )
    project=relationship(
        "Project",
        back_populates="tasks",

    )
    creator=relationship(
        "User",
        foreign_keys=[created_by],
        back_populates="created_tasks",

    )
    assignee=relationship(
        "User",
        foreign_keys=[assigned_to],
        back_populates="assigned_tasks",

    )
    dependencies = relationship(
    "TaskDependency",
    foreign_keys="TaskDependency.task_id",
    back_populates="task",
    cascade="all, delete-orphan",
)

    dependents = relationship(
    "TaskDependency",
    foreign_keys="TaskDependency.depends_on_task_id",
    back_populates="depends_on",
    cascade="all, delete-orphan",
)
    def __repr__(self):
        return f"<Task(id={self.id},title={self.title})>"