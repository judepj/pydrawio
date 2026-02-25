"""Tests for Health Icons integration."""

import pytest
import os
from pydrawio import DiagramEditor
from pydrawio.health_icons import (
    list_icons, search_icons, get_icon_url,
    HealthIconsManager, CLINICAL_ICONS, HEALTHICONS_CATEGORIES
)


class TestHealthIconsModule:
    """Tests for the health_icons module."""

    def test_list_icons(self):
        icons = list_icons()
        assert len(icons) > 50
        assert 'syringe' in icons
        assert 'hospital' in icons
        assert 'doctor' in icons

    def test_list_icons_by_category(self):
        devices = list_icons('devices')
        assert 'syringe' in devices
        assert 'stethoscope' in devices

        people = list_icons('people')
        assert 'doctor' in people
        assert 'nurse' in people

    def test_search_icons(self):
        blood_icons = search_icons('blood')
        assert len(blood_icons) >= 5
        assert 'blood_bag' in blood_icons

        heart_icons = search_icons('heart')
        assert 'heart' in heart_icons

    def test_get_icon_url(self):
        url = get_icon_url('syringe')
        assert 'healthicons' in url
        assert 'syringe' in url
        assert url.endswith('.svg')

    def test_get_icon_url_with_style(self):
        outline_url = get_icon_url('hospital', 'outline')
        filled_url = get_icon_url('hospital', 'filled')
        assert 'outline' in outline_url
        assert 'filled' in filled_url

    def test_icon_url_not_found(self):
        with pytest.raises(ValueError, match="not found"):
            get_icon_url('nonexistent_icon_xyz')

    def test_clinical_icons_mapping(self):
        assert 'syringe' in CLINICAL_ICONS
        assert 'hospital' in CLINICAL_ICONS
        assert 'doctor' in CLINICAL_ICONS

    def test_categories(self):
        assert 'devices' in HEALTHICONS_CATEGORIES
        assert 'people' in HEALTHICONS_CATEGORIES
        assert 'medications' in HEALTHICONS_CATEGORIES


class TestHealthIconsInDiagram:
    """Tests for health icons in DiagramEditor."""

    def test_add_health_icon(self, editor_with_diagram):
        icon_id = editor_with_diagram.add_health_icon('icon1', 'syringe', x=100, y=100)
        assert icon_id == 'icon1'
        elements = editor_with_diagram.list_elements()
        assert 'icon1' in elements

    def test_add_health_icon_to_box(self, editor_with_diagram):
        editor_with_diagram.add_box('box1', 50, 50, 110, 125, 'Test Box')
        icon_id = editor_with_diagram.add_health_icon_to_box('box1', 'hospital', position='top-left')
        elements = editor_with_diagram.list_elements()
        assert 'box1' in elements
        assert icon_id in elements

    def test_add_clinical_icon(self, editor_with_diagram):
        editor_with_diagram.add_clinical_icon('c1', 'consent', x=50, y=50)
        editor_with_diagram.add_clinical_icon('c2', 'screening', x=100, y=50)
        editor_with_diagram.add_clinical_icon('c3', 'follow_up', x=150, y=50)
        editor_with_diagram.add_clinical_icon('c4', 'adverse_event', x=200, y=50)
        elements = editor_with_diagram.list_elements()
        assert 'c1' in elements
        assert 'c2' in elements
        assert 'c3' in elements
        assert 'c4' in elements

    def test_list_health_icons_from_editor(self, editor_with_diagram):
        icons = editor_with_diagram.list_health_icons()
        assert len(icons) > 50
        devices = editor_with_diagram.list_health_icons('devices')
        assert 'syringe' in devices

    def test_search_health_icons_from_editor(self, editor_with_diagram):
        results = editor_with_diagram.search_health_icons('blood')
        assert 'blood_bag' in results

    def test_clinical_trial_diagram(self, editor_with_diagram, tmp_path):
        editor_with_diagram.load_theme('medical')

        phases = [
            ('admission', 'ADMISSION', 50),
            ('screening', 'SCREENING', 180),
            ('consent', 'CONSENT', 310),
            ('treatment', 'TREATMENT', 440),
            ('followup', 'FOLLOW-UP', 570),
        ]
        icons = ['hospital', 'microscope', 'prescription', 'syringe', 'stethoscope']

        for i, (id_, label, x) in enumerate(phases):
            editor_with_diagram.add_box(id_, x, 50, 110, 125, label)
            editor_with_diagram.add_health_icon_to_box(id_, icons[i], position='top-left')

        for i in range(len(phases) - 1):
            editor_with_diagram.add_arrow(f'arrow_{i}', phases[i][0], phases[i+1][0])

        output_path = str(tmp_path / 'clinical_trial_health_icons.drawio')
        editor_with_diagram.save(output_path)
        assert os.path.exists(output_path)

        elements = editor_with_diagram.list_elements()
        assert len(elements) >= 9
