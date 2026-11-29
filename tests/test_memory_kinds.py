"""Tests for task and user_query memory kinds."""

from __future__ import annotations

from athena.domain import memory_service
from athena.models import MemoryCreate


def test_create_task_memory(conn):
    mem = memory_service.create_task_memory(
        conn,
        title="Review quarterly report",
        description="Review Q3 financials",
        priority="high",
        estimated_minutes=45,
        due_date="2024-02-15",
        status="todo",
    )
    assert mem.id is not None
    assert mem.kind == "task"
    assert mem.approved is True
    assert "Review quarterly report" in mem.content
    assert "Priority: high" in mem.content
    assert "Estimated: 45 minutes" in mem.content
    assert "Due: 2024-02-15" in mem.content
    assert "Status: todo" in mem.content


def test_create_task_memory_minimal(conn):
    mem = memory_service.create_task_memory(
        conn,
        title="Simple task",
    )
    assert mem.kind == "task"
    assert "Simple task" in mem.content
    assert mem.approved is True


def test_create_query_memory(conn):
    mem = memory_service.create_query_memory(
        conn,
        query="What are my overdue tasks?",
    )
    assert mem.id is not None
    assert mem.kind == "user_query"
    assert mem.approved is False
    assert mem.content == "What are my overdue tasks?"
    assert mem.source == "ai_chat"


def test_search_task_memories(conn):
    memory_service.create_task_memory(
        conn,
        title="Review report",
        priority="critical",
        status="todo",
        source="task_manager",
    )
    memory_service.create_task_memory(
        conn,
        title="Buy groceries",
        priority="low",
        status="done",
        source="task_manager",
    )

    # Search by keyword
    results = memory_service.search_memories(conn, "report")
    assert len(results) == 1
    assert results[0].kind == "task"
    assert results[0].title == "Review report" if hasattr(results[0], 'title') else True

    # Search by kind
    results = memory_service.search_memories(conn, "", kind="task")
    assert len(results) == 2

    results = memory_service.search_memories(conn, "", kind="user_query")
    assert len(results) == 0


def test_search_query_memories(conn):
    memory_service.create_query_memory(conn, query="Schedule a meeting")
    memory_service.create_query_memory(conn, query="Check email")

    results = memory_service.search_memories(conn, "meeting", kind="user_query")
    assert len(results) == 1
    assert results[0].content == "Schedule a meeting"
