"""IconsMixin - Add icons to draw.io diagrams."""

from lxml import etree
import base64

# Import pyconify for cached icon access
try:
    import pyconify
    PYCONIFY_AVAILABLE = True
except ImportError:
    PYCONIFY_AVAILABLE = False

# Import health icons module
try:
    from ..health_icons import get_icon_url as health_icon_url, list_icons as list_health_icons, search_icons as search_health_icons
    HEALTH_ICONS_AVAILABLE = True
except ImportError:
    HEALTH_ICONS_AVAILABLE = False


class IconsMixin:
    """Mixin providing icon operations."""

    def add_icon(self, element_id=None, url=None, x=0, y=0,
                 width=40, height=40):
        """Add an icon from a URL (e.g., Iconify).

        Args:
            element_id: ID for the new icon (auto-generated if None)
            url: URL of the icon (Iconify, or any image URL)
            x: X position
            y: Y position
            width: Icon width
            height: Icon height

        Returns:
            The element ID of the created icon
        """
        if self.root is None:
            raise ValueError("No diagram loaded. Call create() or open() first.")

        if element_id is None:
            element_id = self._generate_id()

        if url is None:
            raise ValueError("URL is required for add_icon")

        # Icon style
        style = (
            f"shape=image;verticalLabelPosition=bottom;labelBackgroundColor=default;"
            f"verticalAlign=top;aspect=fixed;imageAspect=0;image={url};"
        )

        cell = etree.SubElement(self.root, 'mxCell')
        cell.set('id', str(element_id))
        cell.set('value', '')
        cell.set('style', style)
        cell.set('vertex', '1')
        cell.set('parent', '1')

        geom = etree.SubElement(cell, 'mxGeometry')
        geom.set('x', str(x))
        geom.set('y', str(y))
        geom.set('width', str(width))
        geom.set('height', str(height))
        geom.set('as', 'geometry')

        return element_id

    def add_iconify_icon(self, element_id=None, icon_set="mdi", icon_name="help",
                         color="404040", x=0, y=0, width=40, height=40):
        """Add an icon from Iconify.

        Args:
            element_id: ID for the new icon (auto-generated if None)
            icon_set: Iconify icon set (e.g., 'mdi', 'fa', 'carbon')
            icon_name: Icon name within the set
            color: Hex color without # (default '404040')
            x: X position
            y: Y position
            width: Icon width
            height: Icon height

        Returns:
            The element ID of the created icon
        """
        url = f"https://api.iconify.design/{icon_set}/{icon_name}.svg?color=%23{color}"
        return self.add_icon(element_id, url, x, y, width, height)

    def add_icon_to_box(self, box_id, url=None, position='top-left',
                        icon_set=None, icon_name=None, color="404040",
                        size=35, padding=5):
        """Add an icon inside a box.

        Args:
            box_id: ID of the parent box
            url: Direct URL for the icon (optional)
            position: 'top-left', 'top-right', 'center', 'top-center'
            icon_set: Iconify icon set (if url not provided)
            icon_name: Iconify icon name (if url not provided)
            color: Icon color (for Iconify)
            size: Icon size
            padding: Padding from box edges

        Returns:
            The element ID of the created icon
        """
        box = self.get_element(box_id)
        if box is None:
            raise ValueError(f"Box '{box_id}' not found")

        geom = box.find('mxGeometry')
        if geom is None:
            raise ValueError(f"Box '{box_id}' has no geometry")

        box_x = float(geom.get('x', 0))
        box_y = float(geom.get('y', 0))
        box_w = float(geom.get('width', 120))
        box_h = float(geom.get('height', 60))

        # Calculate position
        if position == 'top-left':
            x = box_x + padding
            y = box_y + padding
        elif position == 'top-right':
            x = box_x + box_w - size - padding
            y = box_y + padding
        elif position == 'top-center':
            x = box_x + (box_w - size) / 2
            y = box_y + padding
        elif position == 'center':
            x = box_x + (box_w - size) / 2
            y = box_y + (box_h - size) / 2
        else:
            x = box_x + padding
            y = box_y + padding

        # Build URL if not provided
        if url is None:
            if icon_set and icon_name:
                url = f"https://api.iconify.design/{icon_set}/{icon_name}.svg?color=%23{color}"
            else:
                raise ValueError("Either url or (icon_set, icon_name) required")

        return self.add_icon(None, url, x, y, size, size)

    def add_base64_icon(self, element_id=None, image_data=None, mime_type="image/png",
                        x=0, y=0, width=40, height=40):
        """Add an icon from base64-encoded image data.

        Args:
            element_id: ID for the new icon (auto-generated if None)
            image_data: Base64-encoded image data (or raw bytes)
            mime_type: MIME type ('image/png', 'image/svg+xml', etc.)
            x: X position
            y: Y position
            width: Icon width
            height: Icon height

        Returns:
            The element ID of the created icon
        """
        if isinstance(image_data, bytes):
            image_data = base64.b64encode(image_data).decode('utf-8')

        url = f"data:{mime_type};base64,{image_data}"
        return self.add_icon(element_id, url, x, y, width, height)

    # =========================================================================
    # Health Icons Integration (healthicons.org)
    # =========================================================================

    def add_health_icon(self, element_id=None, icon_name="hospital",
                        style='outline', x=0, y=0, width=40, height=40):
        """Add a health icon from healthicons.org.

        Args:
            element_id: ID for the new icon (auto-generated if None)
            icon_name: Icon name (e.g., 'syringe', 'hospital', 'doctor')
                      or category/name (e.g., 'devices/syringe')
            style: 'outline', 'filled', 'outline-24px', or 'filled-24px'
            x: X position
            y: Y position
            width: Icon width
            height: Icon height

        Returns:
            The element ID of the created icon

        Example:
            editor.add_health_icon('icon1', 'syringe', x=100, y=100)
            editor.add_health_icon('icon2', 'devices/iv_bag', x=200, y=100)
        """
        if not HEALTH_ICONS_AVAILABLE:
            raise ImportError("Health icons module not available")

        url = health_icon_url(icon_name, style)
        return self.add_icon(element_id, url, x, y, width, height)

    def add_health_icon_to_box(self, box_id, icon_name="hospital",
                               style='outline', position='top-left',
                               size=35, padding=5):
        """Add a health icon inside a box.

        Args:
            box_id: ID of the parent box
            icon_name: Health icon name (e.g., 'syringe', 'doctor')
            style: 'outline' or 'filled'
            position: 'top-left', 'top-right', 'center', 'top-center'
            size: Icon size
            padding: Padding from box edges

        Returns:
            The element ID of the created icon

        Example:
            editor.add_box('admission', 50, 50, 110, 125, 'ADMISSION')
            editor.add_health_icon_to_box('admission', 'clipboard', position='top-left')
        """
        if not HEALTH_ICONS_AVAILABLE:
            raise ImportError("Health icons module not available")

        box = self.get_element(box_id)
        if box is None:
            raise ValueError(f"Box '{box_id}' not found")

        geom = box.find('mxGeometry')
        if geom is None:
            raise ValueError(f"Box '{box_id}' has no geometry")

        box_x = float(geom.get('x', 0))
        box_y = float(geom.get('y', 0))
        box_w = float(geom.get('width', 120))
        box_h = float(geom.get('height', 60))

        # Calculate position
        if position == 'top-left':
            x = box_x + padding
            y = box_y + padding
        elif position == 'top-right':
            x = box_x + box_w - size - padding
            y = box_y + padding
        elif position == 'top-center':
            x = box_x + (box_w - size) / 2
            y = box_y + padding
        elif position == 'center':
            x = box_x + (box_w - size) / 2
            y = box_y + (box_h - size) / 2
        else:
            x = box_x + padding
            y = box_y + padding

        url = health_icon_url(icon_name, style)
        return self.add_icon(None, url, x, y, size, size)

    def list_health_icons(self, category=None):
        """List available health icons.

        Args:
            category: Optional category to filter by
                     (e.g., 'devices', 'people', 'medications')

        Returns:
            List of icon names

        Categories:
            blood, body, conditions, contraceptives, devices,
            diagnostics, emotions, exercise, graphs, medications,
            nutrition, objects, people, places, ppe,
            shapes, specialties, symbols, typography, vehicles, zoonoses
        """
        if not HEALTH_ICONS_AVAILABLE:
            raise ImportError("Health icons module not available")
        return list_health_icons(category)

    def search_health_icons(self, query):
        """Search for health icons by name.

        Args:
            query: Search term (e.g., 'blood', 'heart', 'doctor')

        Returns:
            List of matching icon names
        """
        if not HEALTH_ICONS_AVAILABLE:
            raise ImportError("Health icons module not available")
        return search_health_icons(query)

    # =========================================================================
    # Clinical Trial Icons (common icons for medical diagrams)
    # =========================================================================

    def add_clinical_icon(self, element_id=None, icon_type="consent",
                          x=0, y=0, width=35, height=35):
        """Add a clinical trial-specific icon.

        Args:
            element_id: ID for the icon
            icon_type: One of:
                - 'consent': Consent/document icon
                - 'enrollment': Group/enrollment icon
                - 'screening': Screening/search icon
                - 'randomization': Randomization/question icon
                - 'follow_up': Calendar/follow-up icon
                - 'adverse_event': Alert/warning icon
                - 'injection': Injection/treatment icon
                - 'blood_draw': Blood collection icon
                - 'vitals': Vital signs icon
                - 'ecg': ECG/cardiac monitoring icon
                - 'lab': Laboratory test icon
                - 'imaging': Imaging/scan icon
            x, y: Position
            width, height: Size

        Returns:
            Element ID of the created icon
        """
        # Map clinical icon types to health icons
        clinical_map = {
            'consent': 'prescription',  # Document icon
            'enrollment': 'people',
            'screening': 'microscope',
            'randomization': 'pills',  # Treatment assignment
            'follow_up': 'stethoscope',
            'adverse_event': 'alert',
            'injection': 'syringe',
            'blood_draw': 'blood_bag',
            'vitals': 'bp_monitor',
            'ecg': 'ecg',
            'lab': 'lab_test',
            'imaging': 'xray',
            'hospital': 'hospital',
            'doctor': 'doctor',
            'nurse': 'nurse',
            'patient': 'patient',
        }

        icon_name = clinical_map.get(icon_type, icon_type)

        if HEALTH_ICONS_AVAILABLE:
            return self.add_health_icon(element_id, icon_name, 'outline', x, y, width, height)
        else:
            # Fallback to MDI icons
            mdi_map = {
                'consent': 'file-document-outline',
                'enrollment': 'account-group',
                'screening': 'magnify',
                'randomization': 'dice-multiple',
                'follow_up': 'calendar-check',
                'adverse_event': 'alert-circle',
                'injection': 'needle',
                'blood_draw': 'water',
                'vitals': 'heart-pulse',
                'ecg': 'heart-pulse',
                'lab': 'flask',
                'imaging': 'radioactive',
                'hospital': 'hospital-building',
                'doctor': 'doctor',
                'nurse': 'account-nurse',
                'patient': 'account',
            }
            mdi_name = mdi_map.get(icon_type, 'help')
            return self.add_iconify_icon(element_id, 'mdi', mdi_name, '404040', x, y, width, height)

    # =========================================================================
    # Pyconify Integration (100,000+ icons with caching)
    # =========================================================================

    def add_pyconify_icon(self, element_id=None, icon_set="mdi", icon_name="help",
                          color=None, x=0, y=0, width=40, height=40):
        """Add icon using pyconify (cached, offline-capable).

        Example:
            editor.add_pyconify_icon('i1', 'mdi', 'hospital', '#404040', 100, 100)
        """
        if not PYCONIFY_AVAILABLE:
            color_str = color.lstrip('#') if color else '404040'
            return self.add_iconify_icon(element_id, icon_set, icon_name, color_str, x, y, width, height)

        svg_bytes = pyconify.svg(icon_set, icon_name, color=color)
        svg_b64 = base64.b64encode(svg_bytes).decode('utf-8')
        url = f"data:image/svg+xml;base64,{svg_b64}"
        return self.add_icon(element_id, url, x, y, width, height)

    def search_icons(self, query, limit=20):
        """Search all icon sets. Returns list of 'set:name' strings."""
        if not PYCONIFY_AVAILABLE:
            raise ImportError("pyconify not available. pip install pyconify")
        result = pyconify.search(query, limit=limit)
        return result.get('icons', [])

    def list_icon_collections(self):
        """List all available icon collections."""
        if not PYCONIFY_AVAILABLE:
            raise ImportError("pyconify not available. pip install pyconify")
        return pyconify.collections()

    def get_icon_svg(self, icon_set, icon_name, color=None):
        """Get raw SVG content for an icon."""
        if not PYCONIFY_AVAILABLE:
            raise ImportError("pyconify not available. pip install pyconify")
        return pyconify.svg(icon_set, icon_name, color=color)

    def is_pyconify_available(self):
        """Check if pyconify is available."""
        return PYCONIFY_AVAILABLE
