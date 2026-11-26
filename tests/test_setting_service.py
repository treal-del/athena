"""Tests for setting domain operations (availability settings)."""

from __future__ import annotations

from datetime import time

import pytest

from athena.domain import setting_service
from athena.domain.setting_service import AvailabilitySettings


def test_get_availability_creates_defaults(conn):
    settings = setting_service.get_availability(conn)
    assert settings.work_start == time(9, 0)
    assert settings.work_end == time(17, 0)
    assert settings.lunch_start == time(12, 0)
    assert settings.lunch_end == time(13, 0)
    assert settings.break_every_minutes == 120
    assert settings.break_duration_minutes == 15


def test_save_and_get_availability(conn):
    new_settings = AvailabilitySettings(
        work_start=time(8, 0),
        work_end=time(18, 0),
        lunch_start=time(13, 0),
        lunch_end=time(14, 0),
        break_every_minutes=90,
        break_duration_minutes=10,
    )
    setting_service.save_availability(conn, new_settings)

    saved = setting_service.get_availability(conn)
    assert saved.work_start == time(8, 0)
    assert saved.work_end == time(18, 0)
    assert saved.lunch_start == time(13, 0)
    assert saved.lunch_end == time(14, 0)
    assert saved.break_every_minutes == 90
    assert saved.break_duration_minutes == 10


def test_save_availability_persists_across_calls(conn):
    # First save
    setting_service.save_availability(
        conn,
        AvailabilitySettings(work_start=time(10, 0), work_end=time(15, 0)),
    )

    # Second save overrides
    setting_service.save_availability(
        conn,
        AvailabilitySettings(work_start=time(7, 0), work_end=time(20, 0)),
    )

    settings = setting_service.get_availability(conn)
    assert settings.work_start == time(7, 0)
    assert settings.work_end == time(20, 0)


def test_to_planning_availability(conn):
    settings = AvailabilitySettings(
        work_start=time(9, 0),
        work_end=time(17, 0),
        lunch_start=time(12, 0),
        lunch_end=time(13, 0),
        break_every_minutes=120,
        break_duration_minutes=15,
    )
    avail = settings.to_planning_availability()
    assert avail.work_start == time(9, 0)
    assert avail.work_end == time(17, 0)
    assert avail.lunch_start == time(12, 0)
    assert avail.lunch_end == time(13, 0)
    assert avail.break_every_minutes == 120
    assert avail.break_duration_minutes == 15