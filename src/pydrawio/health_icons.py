"""Health Icons Integration - Download and manage medical/clinical icons.

Integrates icons from:
- healthicons.org (CC0 license, 3500+ clinical icons)
- svg.health (free medical icons)
"""

import os
import json
import urllib.request
import urllib.error
from pathlib import Path


# Health Icons categories (from healthicons.org)
HEALTHICONS_CATEGORIES = [
    'blood', 'body', 'conditions', 'contraceptives', 'devices',
    'diagnostics', 'emotions', 'exercise', 'graphs', 'medications',
    'nutrition', 'objects', 'people', 'places', 'ppe',
    'shapes', 'specialties', 'symbols', 'typography', 'vehicles', 'zoonoses'
]

# Health Icons GitHub raw URL base
HEALTHICONS_BASE_URL = "https://raw.githubusercontent.com/resolvetosavelives/healthicons/main/public/icons/svg"

# Common clinical icons mapping (name -> category/filename)
CLINICAL_ICONS = {
    # Blood
    'blood_bag': 'blood/blood_bag',
    'blood_drop': 'blood/blood_drop',
    'blood_cells': 'blood/blood_cells',
    'blood_pressure': 'blood/blood_pressure',
    'blood_rh_negative': 'blood/blood_rh_negative',
    'blood_rh_positive': 'blood/blood_rh_positive',

    # Body
    'body': 'body/body',
    'brain': 'body/brain',
    'heart': 'body/heart_organ',
    'lungs': 'body/lungs',
    'kidney': 'body/kidney',
    'liver': 'body/liver',
    'stomach': 'body/stomach',
    'intestine': 'body/intestine',
    'bone': 'body/bone',
    'spine': 'body/spine',

    # Conditions
    'fever': 'conditions/fever',
    'headache': 'conditions/headache',
    'cough': 'conditions/cough',
    'diabetes': 'conditions/diabetes',
    'hypertension': 'conditions/hypertension',
    'cancer': 'conditions/cancer',
    'covid': 'conditions/covid_19',
    'virus': 'conditions/virus',

    # Devices
    'stethoscope': 'devices/stethoscope',
    'syringe': 'devices/syringe',
    'iv_bag': 'devices/iv_bag',
    'thermometer': 'devices/thermometer',
    'pacemaker': 'devices/pacemaker',
    'ventilator': 'devices/ventilator',
    'defibrillator': 'devices/defibrillator',
    'wheelchair': 'devices/wheelchair',
    'crutches': 'devices/crutches',
    'glucometer': 'devices/glucometer',
    'bp_monitor': 'devices/blood_pressure_monitor',
    'ecg': 'devices/electrocardiogram',

    # Diagnostics
    'xray': 'diagnostics/x_ray',
    'mri': 'diagnostics/mri',
    'ct_scan': 'diagnostics/ct_scan',
    'ultrasound': 'diagnostics/ultrasound',
    'microscope': 'diagnostics/microscope',
    'lab_test': 'diagnostics/lab',
    'specimen': 'diagnostics/specimen',
    'urine_test': 'diagnostics/urine',

    # Medications
    'pills': 'medications/pills',
    'capsule': 'medications/capsule',
    'injection': 'medications/injection',
    'inhaler': 'medications/inhaler',
    'medicine_bottle': 'medications/medicine_bottle',
    'prescription': 'medications/prescription',
    'pharmacy': 'medications/pharmacy',

    # People
    'doctor': 'people/doctor',
    'nurse': 'people/nurse',
    'patient': 'people/patient',
    'surgeon': 'people/surgeon',
    'health_worker': 'people/health_worker',
    'community_health_worker': 'people/community_health_worker',
    'family': 'people/family',
    'elderly': 'people/elderly',
    'child': 'people/child',
    'baby': 'people/baby',
    'pregnant': 'people/pregnant',

    # Places
    'hospital': 'places/hospital',
    'clinic': 'places/clinic',
    'pharmacy_store': 'places/pharmacy',
    'ambulance': 'places/ambulance',
    'emergency': 'places/emergency',
    'icu': 'places/icu',
    'operating_room': 'places/operating_theater',
    'waiting_room': 'places/waiting_area',

    # PPE
    'mask': 'ppe/mask',
    'n95': 'ppe/n95_mask',
    'face_shield': 'ppe/face_shield',
    'gloves': 'ppe/gloves',
    'gown': 'ppe/gown',
    'goggles': 'ppe/goggles',

    # Symbols
    'medical_cross': 'symbols/medical',
    'caduceus': 'symbols/caduceus',
    'heart_symbol': 'symbols/heart',
    'plus': 'symbols/plus',
    'checkmark': 'symbols/checkmark',
    'alert': 'symbols/alert',
    'info': 'symbols/info',

    # Specialties
    'cardiology': 'specialties/cardiology',
    'neurology': 'specialties/neurology',
    'oncology': 'specialties/oncology',
    'pediatrics': 'specialties/pediatrics',
    'obstetrics': 'specialties/obstetrics',
    'psychiatry': 'specialties/psychiatry',
    'dermatology': 'specialties/dermatology',
    'ophthalmology': 'specialties/ophthalmology',
    'dental': 'specialties/dental',

    # Clinical Trial specific
    'consent': 'symbols/i_documents_accepted',
    'enrollment': 'people/group_discussion_meetingx3',
    'randomization': 'symbols/question',
    'follow_up': 'symbols/calendar',
    'adverse_event': 'symbols/alert_triangle',
    'screening': 'diagnostics/magnifying_glass',
}


class HealthIconsManager:
    """Manage health icons from healthicons.org and svg.health."""

    def __init__(self, cache_dir=None):
        """Initialize the health icons manager.

        Args:
            cache_dir: Directory to cache downloaded icons.
                      Defaults to ~/.cache/healthicons
        """
        if cache_dir is None:
            cache_dir = os.path.join(str(Path.home()), '.cache', 'healthicons')
        self.cache_dir = cache_dir
        os.makedirs(cache_dir, exist_ok=True)

        # Create subdirectories for different styles
        for style in ['outline', 'filled', 'outline-24px', 'filled-24px']:
            os.makedirs(os.path.join(cache_dir, style), exist_ok=True)

    def get_icon_url(self, icon_name, style='outline'):
        """Get the URL for a health icon.

        Args:
            icon_name: Icon name (e.g., 'syringe', 'hospital', 'doctor')
                      or full path (e.g., 'devices/syringe')
            style: 'outline', 'filled', 'outline-24px', or 'filled-24px'

        Returns:
            URL string for the SVG icon
        """
        # Check if it's a known shortcut
        if icon_name in CLINICAL_ICONS:
            icon_path = CLINICAL_ICONS[icon_name]
        elif '/' in icon_name:
            icon_path = icon_name
        else:
            # Try to find it in categories
            icon_path = self._find_icon(icon_name)
            if icon_path is None:
                raise ValueError(f"Icon '{icon_name}' not found. Use category/name format.")

        return f"{HEALTHICONS_BASE_URL}/{style}/{icon_path}.svg"

    def _find_icon(self, icon_name):
        """Try to find an icon by name in known categories."""
        # Check common mappings first
        for shortcut, path in CLINICAL_ICONS.items():
            if icon_name.lower() in shortcut.lower() or shortcut.lower() in icon_name.lower():
                return path
        return None

    def download_icon(self, icon_name, style='outline', force=False):
        """Download an icon and cache it locally.

        Args:
            icon_name: Icon name or path
            style: Icon style
            force: Force re-download even if cached

        Returns:
            Path to the cached SVG file
        """
        url = self.get_icon_url(icon_name, style)

        # Determine cache path
        if icon_name in CLINICAL_ICONS:
            icon_path = CLINICAL_ICONS[icon_name]
        elif '/' in icon_name:
            icon_path = icon_name
        else:
            icon_path = icon_name

        cache_path = os.path.join(self.cache_dir, style, f"{icon_path.replace('/', '_')}.svg")
        os.makedirs(os.path.dirname(cache_path), exist_ok=True)

        # Check cache
        if os.path.exists(cache_path) and not force:
            return cache_path

        # Download
        try:
            urllib.request.urlretrieve(url, cache_path)
            return cache_path
        except urllib.error.HTTPError as e:
            raise ValueError(f"Failed to download icon '{icon_name}': {e}")

    def get_icon_svg(self, icon_name, style='outline', color=None):
        """Get the SVG content for an icon.

        Args:
            icon_name: Icon name or path
            style: Icon style
            color: Optional color to apply (hex, e.g., '#404040')

        Returns:
            SVG content as string
        """
        cache_path = self.download_icon(icon_name, style)

        with open(cache_path, 'r') as f:
            svg_content = f.read()

        # Apply color if specified
        if color:
            if not color.startswith('#'):
                color = '#' + color
            # Replace stroke and fill colors
            svg_content = svg_content.replace('stroke="currentColor"', f'stroke="{color}"')
            svg_content = svg_content.replace('fill="currentColor"', f'fill="{color}"')
            svg_content = svg_content.replace('stroke="#333"', f'stroke="{color}"')
            svg_content = svg_content.replace('fill="#333"', f'fill="{color}"')

        return svg_content

    def list_categories(self):
        """List available icon categories."""
        return HEALTHICONS_CATEGORIES.copy()

    def list_icons(self, category=None):
        """List available icons.

        Args:
            category: Optional category to filter by

        Returns:
            List of icon names or dict of category -> icons
        """
        if category:
            return [name for name, path in CLINICAL_ICONS.items()
                    if path.startswith(category + '/')]
        return list(CLINICAL_ICONS.keys())

    def search_icons(self, query):
        """Search for icons by name.

        Args:
            query: Search term

        Returns:
            List of matching icon names
        """
        query = query.lower()
        matches = []
        for name in CLINICAL_ICONS.keys():
            if query in name.lower():
                matches.append(name)
        return matches


# Singleton instance
_manager = None

def get_manager(cache_dir=None):
    """Get or create the health icons manager singleton."""
    global _manager
    if _manager is None:
        _manager = HealthIconsManager(cache_dir)
    return _manager


def get_icon_url(icon_name, style='outline'):
    """Get URL for a health icon."""
    return get_manager().get_icon_url(icon_name, style)


def download_icon(icon_name, style='outline', force=False):
    """Download a health icon."""
    return get_manager().download_icon(icon_name, style, force)


def get_icon_svg(icon_name, style='outline', color=None):
    """Get SVG content for a health icon."""
    return get_manager().get_icon_svg(icon_name, style, color)


def list_icons(category=None):
    """List available health icons."""
    return get_manager().list_icons(category)


def search_icons(query):
    """Search for health icons."""
    return get_manager().search_icons(query)
