"""Tests for TemplatesMixin."""

import pytest
import os
from pydrawio import DiagramEditor


class TestTemplatesMixin:
    """Tests for template functionality."""

    def test_list_templates(self, editor):
        templates = editor.list_templates()
        assert 'flowchart_vertical' in templates
        assert 'flowchart_horizontal' in templates
        assert 'timeline_horizontal' in templates
        assert 'architecture_3tier' in templates
        assert 'decision_tree' in templates

    def test_get_template(self, editor):
        template = editor.get_template('flowchart_vertical')
        assert template['name'] == 'Vertical Flowchart'
        assert 'layout' in template
        assert 'box_defaults' in template

    def test_get_template_not_found(self, editor):
        with pytest.raises(ValueError, match="not found"):
            editor.get_template('nonexistent_template')

    def test_from_template_flowchart_vertical(self, editor, tmp_path):
        editor.from_template('flowchart_vertical', {
            'steps': ['Input', 'Process', 'Output'],
            'theme': 'minimal'
        })
        elements = editor.list_elements()
        assert len(elements) >= 3

        output_path = str(tmp_path / 'template_flowchart_vertical.drawio')
        editor.save(output_path)
        assert os.path.exists(output_path)

    def test_from_template_flowchart_horizontal(self, editor, tmp_path):
        editor.from_template('flowchart_horizontal', {
            'steps': ['Start', 'Middle', 'End'],
            'theme': 'tech'
        })
        output_path = str(tmp_path / 'template_flowchart_horizontal.drawio')
        editor.save(output_path)
        assert os.path.exists(output_path)

    def test_from_template_timeline_horizontal(self, editor, tmp_path):
        editor.from_template('timeline_horizontal', {
            'phases': [
                {'label': 'Phase 1', 'sub_items': ['Item A', 'Item B']},
                {'label': 'Phase 2', 'sub_items': ['Item C']},
                {'label': 'Phase 3'}
            ],
            'theme': 'medical'
        })
        output_path = str(tmp_path / 'template_timeline.drawio')
        editor.save(output_path)
        assert os.path.exists(output_path)

    def test_from_template_decision_tree(self, editor, tmp_path):
        editor.from_template('decision_tree', {
            'root': {
                'label': 'Is it working?',
                'yes': 'Great!',
                'no': {
                    'label': 'Did you try again?',
                    'yes': 'Keep trying',
                    'no': 'Give up'
                }
            },
            'theme': 'minimal'
        })
        output_path = str(tmp_path / 'template_decision_tree.drawio')
        editor.save(output_path)
        assert os.path.exists(output_path)


class TestCopyStyleFrom:
    """Tests for copy style functionality."""

    def test_copy_style_from(self, editor_with_diagram):
        editor_with_diagram.add_box('box1', 50, 50, 100, 60, 'Styled Box')
        editor_with_diagram.set_fill_color('box1', '#FF0000')
        editor_with_diagram.set_stroke('box1', '#000000', 2)

        editor_with_diagram.add_box('box2', 200, 50, 100, 60, 'Plain Box')
        editor_with_diagram.copy_style_from('box1', 'box2')

        style1 = editor_with_diagram.get_style('box1')
        style2 = editor_with_diagram.get_style('box2')
        assert style1['fillColor'] == style2['fillColor']
        assert style1['strokeColor'] == style2['strokeColor']

    def test_extract_style_palette(self, editor_with_diagram):
        editor_with_diagram.add_box('box1', 50, 50, 100, 60, 'Box 1')
        editor_with_diagram.set_fill_color('box1', '#FF0000')

        editor_with_diagram.add_box('box2', 50, 150, 100, 60, 'Box 2')
        editor_with_diagram.set_fill_color('box2', '#00FF00')

        editor_with_diagram.add_arrow('arrow1', 'box1', 'box2')

        palette = editor_with_diagram.extract_style_palette()
        assert 'box_styles' in palette
        assert 'arrow_styles' in palette
        assert 'style_map' in palette
        assert len(palette['box_styles']) == 2

    def test_apply_style_palette(self, editor_with_diagram):
        editor_with_diagram.add_box('source1', 50, 50, 100, 60, 'Source 1')
        editor_with_diagram.set_fill_color('source1', '#FF0000')

        editor_with_diagram.add_box('source2', 50, 150, 100, 60, 'Source 2')
        editor_with_diagram.set_fill_color('source2', '#00FF00')

        palette = editor_with_diagram.extract_style_palette()

        editor_with_diagram.add_box('target1', 200, 50, 100, 60, 'Target 1')
        editor_with_diagram.add_box('target2', 200, 150, 100, 60, 'Target 2')

        editor_with_diagram.apply_style_palette(palette, {
            'target1': 0,
            'target2': 1
        })

        source1_style = editor_with_diagram.get_style('source1')
        target1_style = editor_with_diagram.get_style('target1')
        assert source1_style['fillColor'] == target1_style['fillColor']
