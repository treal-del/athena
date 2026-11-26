"""Tests for project domain operations."""

from __future__ import annotations

from athena.domain import project_service
from athena.models import (
    MilestoneCreate,
    NoteCreate,
    ProjectCreate,
    ProjectUpdate,
)


def _make_project(conn, **kwargs):
    data = dict(
        title="Test Project",
        description="",
        status="active",
    )
    data.update(kwargs)
    return project_service.create_project(conn, ProjectCreate(**data))


def test_create_and_get_project(conn):
    p = _make_project(conn, title="Build website", description="A company site",
                      status="active")
    assert p.id is not None
    assert p.title == "Build website"
    assert p.description == "A company site"
    assert p.status == "active"
    assert p.created_at
    assert p.updated_at

    fetched = project_service.get_project(conn, p.id)
    assert fetched is not None
    assert fetched.title == "Build website"


def test_get_project_missing(conn):
    assert project_service.get_project(conn, 99999) is None


def test_list_projects(conn):
    _make_project(conn, title="Project A", status="active")
    _make_project(conn, title="Project B", status="archived")
    _make_project(conn, title="Project C", status="active")

    all_projects = project_service.list_projects(conn)
    assert len(all_projects) == 3

    active = project_service.list_projects(conn, status="active")
    assert len(active) == 2
    assert {p.title for p in active} == {"Project A", "Project C"}

    archived = project_service.list_projects(conn, status="archived")
    assert len(archived) == 1
    assert archived[0].title == "Project B"


def test_update_project(conn):
    p = _make_project(conn, title="Original")
    updated = project_service.update_project(
        conn, p.id,
        ProjectUpdate(title="Renamed", status="completed"),
    )
    assert updated.title == "Renamed"
    assert updated.status == "completed"

    # Empty update returns the project unchanged
    no_change = project_service.update_project(
        conn, p.id, ProjectUpdate()
    )
    assert no_change.title == "Renamed"


def test_update_project_missing(conn):
    result = project_service.update_project(
        conn, 99999, ProjectUpdate(title="Nope")
    )
    assert result is None


def test_delete_project(conn):
    p = _make_project(conn)
    assert project_service.delete_project(conn, p.id) is True
    assert project_service.get_project(conn, p.id) is None
    assert project_service.delete_project(conn, p.id) is False


def test_create_and_list_milestones(conn):
    p = _make_project(conn)

    m1 = project_service.create_milestone(
        conn,
        MilestoneCreate(project_id=p.id, title="Design", due_date="2024-02-01",
                        status="upcoming"),
    )
    m2 = project_service.create_milestone(
        conn,
        MilestoneCreate(project_id=p.id, title="Build", due_date=None,
                        status="in_progress"),
    )

    milestones = project_service.list_milestones(conn, p.id)
    assert len(milestones) == 2
    titles = {m.title for m in milestones}
    assert titles == {"Design", "Build"}


def test_create_and_list_notes(conn):
    p = _make_project(conn)

    n1 = project_service.create_note(
        conn, NoteCreate(project_id=p.id, content="First note"),
    )
    n2 = project_service.create_note(
        conn, NoteCreate(project_id=p.id, content="Second note"),
    )

    notes = project_service.list_notes(conn, p.id)
    assert len(notes) == 2
    contents = {n.content for n in notes}
    assert contents == {"First note", "Second note"}


def test_create_milestone_invalid_title(conn):
    p = _make_project(conn)
    from pydantic import ValidationError
    try:
        project_service.create_milestone(
            conn,
            MilestoneCreate(project_id=p.id, title="", status="upcoming"),
        )
        assert False, "Should have raised ValidationError"
    except ValidationError:
        pass