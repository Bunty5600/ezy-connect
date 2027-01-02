
from sqlalchemy.orm import configure_mappers

from app.db.base import Base
from app.models import (
    User,
    Workspace,
    WorkspaceMember,
    Project,
    Task,
    TaskDependency,
    Discussion,
    DiscussionMessage,
    Decision,
    Agent,
    AgentRun,
    KnowledgeDocument,
    AuditLog,
)


def test_all_models_registered():
    expected_tables = {
        "users",
        "workspaces",
        "workspace_members",
        "projects",
        "tasks",
        "task_dependencies",
        "discussions",
        "discussion_messages",
        "decisions",
        "agents",
        "agent_runs",
        "knowledge_documents",
        "audit_logs",
    }

    actual_tables = set(Base.metadata.tables.keys())

    assert actual_tables == expected_tables


def test_all_foreign_keys_are_valid():
    for table in Base.metadata.tables.values():
        for column in table.columns:
            for foreign_key in column.foreign_keys:
                assert foreign_key.column is not None


def test_all_relationships_configure():
    configure_mappers()

    assert True
