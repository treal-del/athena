# Athena — Personal AI Assistant v0.2

A local-first, modular personal assistant for managing tasks, schedules,
memories, goals, projects, and progress reports. **v0.2 works without any AI
API key** — deterministic features never call a model and never fake
intelligence.

## Tech stack

- Python 3.9+
- [Streamlit] — interface
- [SQLite] — persistent local storage
- [Pydantic] — validation
- [pytest] — automated tests

## Install

1. Install Python (3.9 or newer) if you don't have it.
2. Clone or copy this folder, then open a terminal in it.
3. Create a virtual environment (recommended):

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

4. Install dependencies:

   ```powershell
   pip install -r requirements.txt
   pip install -r requirements-dev.txt   # for running tests
   ```

## Run the application

```powershell
streamlit run ui/app.py
```

Then open the URL Streamlit prints (usually `http://localhost:8501`).

## What v0.2 does

- **Dashboard** — today's tasks, overdue tasks, upcoming deadlines, recent
  progress, weekly completion bar chart, and Top Priorities section.
- **Task manager** — create, edit, delete tasks with priority, estimated
  minutes, due date, status, and completion timestamps. Tasks survive restarts
  (SQLite). Priority badges shown as emoji: 🔴 Critical, 🟠 High, 🟡 Medium,
  🟢 Low.
- **Schedule planner** — builds a day-by-day schedule around fixed
  commitments, respecting durations, breaks, deadlines, and your availability.
  Configurable work hours, lunch breaks, and short breaks persisted to your
  local database. Conflicting fixed events are detected and reported; the
  planner never schedules over them.
- **Memory manager** — save profile facts, goals, events, and knowledge notes;
  search with timestamps and source; approve, edit, and delete memories.
- **Projects** — milestones, linked tasks, notes, status. Click "View" on any
  project card to open its detail page with full milestones, linked tasks, and
  notes.
- **AI Chat** *(deterministic mode)* — conversational interface with explicit
  tool permissions (create tasks, search/edit/delete memories, create projects).
  Requires your approval before executing any tool. No AI call is made unless a
  provider is configured. All tool calls require your explicit approval.
- **Reports** — daily and weekly reports from real database records, with facts
  separated from estimates.
- **Export / backup** — download the SQLite database, a JSON export, or a zip archive.

## AI integration

v0.2 ships with a deterministic provider (`athena/ai/base.py`). It returns a
clear message when no AI provider is configured and never invents answers. A
future model provider can be added by subclassing `AIProvider`; the interface
supports tool calling with validated arguments, explicit tool permissions,
memory retrieval, context limits, and error handling. Model-generated text is
never executed as code.

### Configure an AI API key

1. Copy `.env.example` to `.env`.
2. Set `ATHENA_AI_PROVIDER` and `ATHENA_AI_API_KEY`.
3. Or use the Settings page → "AI provider" section to save your API key
   directly into `.env`.

Credentials are never logged or displayed.

## Project detail pages

Open any project from the Projects page by clicking **"View"** (navigates to
`?project_id=<id>`). Project detail pages show:

- Project metadata (title, description, status, updated date)
- Milestones with due dates and status
- Linked tasks with completion checkboxes
- Notes with creation timestamps

## Configurable availability

Your workday schedule (start/end times, lunch break, short breaks) is now
configurable and persisted to your local SQLite database via the Settings page.
The schedule planner reads these defaults when building schedules.

## Settings

- **Database** — view path and data directory.
- **Planner availability** — configure work day start/end, lunch, and breaks.
- **AI provider** — save your API key to `.env` (never logged or displayed).
- **Security & privacy** — data storage and safety guarantees.

## Deployment on Streamlit Cloud

Athena uses SQLite for local storage. On Streamlit Cloud, the filesystem is
ephemeral — data resets on every redeploy. To persist data:

1. Connect your GitHub repo to [Streamlit Cloud](https://streamlit.io/cloud).
2. Add `.streamlit/secrets.toml` via the app settings (copy from
   `.streamlit/secrets.toml.example`).
3. Set `ATHENA_DATA_DIR=/tmp/athena_data` in secrets to use writable temp
   storage.
4. Download your data regularly via **Export / Backup** in the app.
5. On redeploy, upload your backup via **Export / Backup → Restore** (or
   replace `/tmp/athena_data/athena.db`).

See `.streamlit/config.toml` for server and theme settings.

```powershell
pytest
```

Tests cover persistence, task operations, memory retrieval, scheduling
conflicts, reporting, and project detail. All tests pass on every change.

## Limitations (honest)

- No AI model is integrated by default; AI-driven reasoning is unavailable
  until a provider is implemented and configured.
- The scheduler is a deterministic greedy planner, not an optimizing solver.
- Memory search is a simple keyword (LIKE) search, not semantic/vector search.
- No user authentication; the app assumes a single local user.
- File-level DB copy is used for backup; concurrent writers are not supported.
- SQLite database is ephemeral on Streamlit Cloud (data resets on redeploy).
  Use Export / Backup to download your data regularly.

## Security & privacy

- Data is stored locally in SQLite by default; nothing is sent to a network
  service unless you configure an AI provider.
- Never store passwords, tokens, or private keys in memories.
- API credentials belong in environment variables (`.env`), never in source or
  the database.
- Model output is never executed as Python or shell code.

[Streamlit]: https://streamlit.io
[SQLite]: https://sqlite.org
[Pydantic]: https://docs.pydantic.dev
[pytest]: https://docs.pytest.org

## Tests

```powershell
pytest
```

Tests cover persistence, task operations, memory retrieval, scheduling
conflicts, reporting, and project detail. All tests pass on every change.