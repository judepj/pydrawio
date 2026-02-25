"""Shared pytest fixtures for pydrawio tests."""

import pytest
from pydrawio import DiagramEditor


@pytest.fixture
def editor():
    """Return a fresh DiagramEditor instance."""
    return DiagramEditor()


@pytest.fixture
def editor_with_diagram():
    """Return a DiagramEditor with an empty diagram created."""
    ed = DiagramEditor()
    ed.create()
    return ed
