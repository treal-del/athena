"""Tests for the AI chat module (tool definitions, permission logic)."""

from __future__ import annotations

from athena.ai import ToolDefinition
from ui.components.ai_chat import TOOLS, _get_tool_choices


def test_tools_are_defined():
    """All expected tools exist with correct names."""
    assert "create_task" in TOOLS
    assert "search_memories" in TOOLS
    assert "update_memory" in TOOLS
    assert "delete_memory" in TOOLS
    assert "create_project" in TOOLS
    assert len(TOOLS) == 5


def test_tool_definitions_have_required_fields():
    """Every tool has name, description, parameters, permission_required."""
    for name, tool in TOOLS.items():
        assert isinstance(tool, ToolDefinition)
        assert tool.name == name
        assert isinstance(tool.description, str)
        assert len(tool.description) > 0
        assert isinstance(tool.parameters, dict)
        assert tool.parameters.get("type") == "object"
        assert tool.permission_required is True


def test_get_tool_choices_returns_empty_by_default(monkeypatch):
    """No tools approved by default."""
    # Ensure no session state keys are set
    monkeypatch.delenv("STREAMLIT_SERVER_HEADLESS", raising=False)
    import streamlit as st
    # Clear any session state keys related to AI tools
    for key in ("ai_task_tools", "ai_memory_tools", "ai_edit_tools",
                "ai_project_tools"):
        st.session_state.pop(key, None)

    choices = _get_tool_choices()
    assert choices == []


def test_get_tool_choices_returns_approved_tools(monkeypatch):
    """Only explicitly approved tools are returned."""
    import streamlit as st
    st.session_state["ai_task_tools"] = True
    st.session_state["ai_memory_tools"] = True
    st.session_state["ai_edit_tools"] = False
    st.session_state["ai_project_tools"] = False

    choices = _get_tool_choices()
    names = {t.name for t in choices}
    assert names == {"create_task", "search_memories"}