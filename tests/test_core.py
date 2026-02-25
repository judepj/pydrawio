"""Tests for CoreMixin."""

import pytest
import os
from pydrawio import DiagramEditor


class TestCreate:
    """Tests for create() method."""

    def test_create_returns_self(self, editor):
        result = editor.create()
        assert result is editor

    def test_create_initializes_root(self, editor):
        editor.create()
        assert editor.root is not None

    def test_create_has_base_cells(self, editor_with_diagram):
        assert editor_with_diagram.get_element('0') is not None
        assert editor_with_diagram.get_element('1') is not None


class TestOpenSave:
    """Tests for open() and save() methods."""

    def test_save_and_open(self, editor_with_diagram, tmp_path):
        editor_with_diagram.add_box('test_box', 100, 100, 50, 50, 'Test')
        path = str(tmp_path / 'test_save.drawio')
        editor_with_diagram.save(path)
        assert os.path.exists(path)

        editor2 = DiagramEditor()
        editor2.open(path)
        assert 'test_box' in editor2.list_elements()

    def test_save_without_path_raises(self, editor_with_diagram):
        with pytest.raises(ValueError):
            editor_with_diagram.save()


class TestGetElement:
    """Tests for get_element() method."""

    def test_get_existing_element(self, editor_with_diagram):
        editor_with_diagram.add_box('mybox', 0, 0, 100, 100, 'Label')
        elem = editor_with_diagram.get_element('mybox')
        assert elem is not None
        assert elem.get('id') == 'mybox'

    def test_get_nonexistent_element(self, editor_with_diagram):
        assert editor_with_diagram.get_element('nonexistent') is None


class TestListElements:
    """Tests for list_elements() method."""

    def test_list_empty_diagram(self, editor_with_diagram):
        elements = editor_with_diagram.list_elements()
        assert elements == []

    def test_list_with_elements(self, editor_with_diagram):
        editor_with_diagram.add_box('box1', 0, 0, 100, 100, 'A')
        editor_with_diagram.add_box('box2', 200, 0, 100, 100, 'B')
        elements = editor_with_diagram.list_elements()
        assert 'box1' in elements
        assert 'box2' in elements


class TestPrintSummary:
    """Tests for print_summary() method."""

    def test_print_summary_returns_self(self, editor_with_diagram, capsys):
        result = editor_with_diagram.print_summary()
        assert result is editor_with_diagram

    def test_print_summary_output(self, editor_with_diagram, capsys):
        editor_with_diagram.add_box('box1', 0, 0, 100, 100, 'Test Box')
        editor_with_diagram.print_summary()
        captured = capsys.readouterr()
        assert 'DRAW.IO DIAGRAM SUMMARY' in captured.out
        assert 'box1' in captured.out
