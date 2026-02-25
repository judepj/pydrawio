"""ThemesMixin - Theme management for draw.io diagrams."""

import json
import os


# Color palettes - semantic color variants for themes
COLOR_PALETTES = {
    'medical': {
        'primary': '#B4C6E7',
        'secondary': '#D9E5F5',
        'success': '#C6EFCE',
        'warning': '#FFF2CC',
        'danger': '#FFD9D9',
        'info': '#E6F2FF',
        'muted': '#F5F5F5',
        'stroke': '#404040',
        'text': '#000000',
        'text_muted': '#404040',
    },
    'default': {
        'primary': '#4A90D9',
        'secondary': '#B8D4F1',
        'success': '#90EE90',
        'warning': '#FFE4B5',
        'danger': '#FFB6C1',
        'info': '#E0F7FA',
        'muted': '#F5F5F5',
        'stroke': '#333333',
        'text': '#000000',
        'text_muted': '#666666',
    },
    'minimal': {
        'primary': '#FFFFFF',
        'secondary': '#F5F5F5',
        'success': '#E8F5E9',
        'warning': '#FFF8E1',
        'danger': '#FFEBEE',
        'info': '#E3F2FD',
        'muted': '#FAFAFA',
        'stroke': '#000000',
        'text': '#000000',
        'text_muted': '#666666',
    },
    'tech': {
        'primary': '#4472C4',
        'secondary': '#5B9BD5',
        'success': '#70AD47',
        'warning': '#FFC000',
        'danger': '#FF6B6B',
        'info': '#00B0F0',
        'muted': '#D6DCE4',
        'stroke': '#2F5496',
        'text': '#FFFFFF',
        'text_muted': '#D6DCE4',
    },
}


# Built-in themes
BUILTIN_THEMES = {
    'medical': {
        'name': 'Medical',
        'palette': 'medical',
        'font_family': 'Times New Roman',
        'box': {
            'fillColor': '#B4C6E7',
            'strokeColor': '#404040',
            'strokeWidth': '1.5',
            'fontFamily': 'Times New Roman',
            'fontSize': '11',
            'fontColor': '#000000'
        },
        'box_secondary': {
            'fillColor': '#D9E5F5',
            'strokeColor': '#404040',
            'strokeWidth': '1.5',
            'fontFamily': 'Times New Roman',
            'fontSize': '11',
            'fontColor': '#000000'
        },
        'sub_box': {
            'fillColor': '#F5F5F5',
            'strokeColor': '#666666',
            'strokeWidth': '1',
            'fontFamily': 'Times New Roman',
            'fontSize': '8',
            'fontColor': '#404040'
        },
        'arrow': {
            'strokeColor': '#404040',
            'strokeWidth': '2'
        },
        'arrow_dashed': {
            'strokeColor': '#404040',
            'strokeWidth': '1.5',
            'dashed': '1',
            'dashPattern': '8 8'
        }
    },
    'tech': {
        'name': 'Tech',
        'box': {
            'fillColor': '#4472C4',
            'strokeColor': '#2F5496',
            'strokeWidth': '2',
            'fontFamily': 'Arial',
            'fontSize': '12',
            'fontColor': '#FFFFFF',
            'rounded': '1'
        },
        'box_secondary': {
            'fillColor': '#5B9BD5',
            'strokeColor': '#2F5496',
            'strokeWidth': '2',
            'fontFamily': 'Arial',
            'fontSize': '12',
            'fontColor': '#FFFFFF',
            'rounded': '1'
        },
        'sub_box': {
            'fillColor': '#D6DCE4',
            'strokeColor': '#5B9BD5',
            'strokeWidth': '1',
            'fontFamily': 'Arial',
            'fontSize': '10',
            'fontColor': '#2F5496'
        },
        'arrow': {
            'strokeColor': '#2F5496',
            'strokeWidth': '2'
        },
        'arrow_dashed': {
            'strokeColor': '#5B9BD5',
            'strokeWidth': '2',
            'dashed': '1',
            'dashPattern': '8 8'
        }
    },
    'minimal': {
        'name': 'Minimal',
        'box': {
            'fillColor': '#FFFFFF',
            'strokeColor': '#000000',
            'strokeWidth': '1',
            'fontFamily': 'Helvetica',
            'fontSize': '11',
            'fontColor': '#000000'
        },
        'box_secondary': {
            'fillColor': '#F5F5F5',
            'strokeColor': '#666666',
            'strokeWidth': '1',
            'fontFamily': 'Helvetica',
            'fontSize': '11',
            'fontColor': '#333333'
        },
        'sub_box': {
            'fillColor': '#FAFAFA',
            'strokeColor': '#CCCCCC',
            'strokeWidth': '1',
            'fontFamily': 'Helvetica',
            'fontSize': '9',
            'fontColor': '#666666'
        },
        'arrow': {
            'strokeColor': '#000000',
            'strokeWidth': '1'
        },
        'arrow_dashed': {
            'strokeColor': '#666666',
            'strokeWidth': '1',
            'dashed': '1',
            'dashPattern': '4 4'
        }
    }
}


class ThemesMixin:
    """Mixin providing theme operations."""

    def __init__(self):
        """Initialize theme-related state."""
        super().__init__()
        self._current_theme = None
        self._themes_dir = None

    def set_themes_dir(self, path):
        """Set the directory for custom themes.

        Args:
            path: Directory path for theme JSON files

        Returns:
            self for method chaining
        """
        self._themes_dir = path
        return self

    def load_theme(self, name):
        """Load a theme by name.

        Args:
            name: Theme name ('medical', 'tech', 'minimal', or custom)

        Returns:
            self for method chaining
        """
        # Check built-in themes first
        if name in BUILTIN_THEMES:
            self._current_theme = BUILTIN_THEMES[name].copy()
            return self

        # Check custom themes directory
        if self._themes_dir:
            theme_path = os.path.join(self._themes_dir, f"{name}.json")
            if os.path.exists(theme_path):
                with open(theme_path, 'r') as f:
                    self._current_theme = json.load(f)
                return self

        raise ValueError(f"Theme '{name}' not found")

    def get_current_theme(self):
        """Get the currently loaded theme.

        Returns:
            Theme dict or None if no theme loaded
        """
        return self._current_theme

    def apply_theme_to_element(self, element_id, element_type='box'):
        """Apply current theme to an element.

        Args:
            element_id: ID of the element
            element_type: 'box', 'box_secondary', 'sub_box', 'arrow', 'arrow_dashed'

        Returns:
            self for method chaining
        """
        if self._current_theme is None:
            raise ValueError("No theme loaded. Call load_theme() first.")

        if element_type not in self._current_theme:
            raise ValueError(f"Theme doesn't define style for '{element_type}'")

        theme_style = self._current_theme[element_type]
        return self.update_style(element_id, **theme_style)

    def apply_theme(self, element_ids=None):
        """Apply current theme to elements.

        Args:
            element_ids: List of (element_id, element_type) tuples,
                        or None to apply to all elements

        Returns:
            self for method chaining
        """
        if self._current_theme is None:
            raise ValueError("No theme loaded. Call load_theme() first.")

        if element_ids is None:
            # Apply to all elements based on their type
            for elem_id in self.list_elements():
                cell = self.get_element(elem_id)
                if cell is not None:
                    if cell.get('edge') == '1':
                        style = self.get_style(elem_id)
                        if style and style.get('dashed') == '1':
                            self.apply_theme_to_element(elem_id, 'arrow_dashed')
                        else:
                            self.apply_theme_to_element(elem_id, 'arrow')
                    elif cell.get('vertex') == '1':
                        self.apply_theme_to_element(elem_id, 'box')
        else:
            for elem_id, elem_type in element_ids:
                self.apply_theme_to_element(elem_id, elem_type)

        return self

    def create_theme(self, name, box_style=None, arrow_style=None, **kwargs):
        """Create a new theme.

        Args:
            name: Theme name
            box_style: Style dict for boxes
            arrow_style: Style dict for arrows
            **kwargs: Additional style types (box_secondary, sub_box, etc.)

        Returns:
            Theme dict
        """
        theme = {'name': name}

        if box_style:
            theme['box'] = box_style
        if arrow_style:
            theme['arrow'] = arrow_style

        theme.update(kwargs)
        return theme

    def save_theme(self, theme, name=None):
        """Save a theme to file.

        Args:
            theme: Theme dict
            name: Filename (without .json), defaults to theme['name']

        Returns:
            Path to saved file
        """
        if self._themes_dir is None:
            raise ValueError("No themes directory set. Call set_themes_dir() first.")

        if name is None:
            name = theme.get('name', 'custom')

        os.makedirs(self._themes_dir, exist_ok=True)
        path = os.path.join(self._themes_dir, f"{name}.json")

        with open(path, 'w') as f:
            json.dump(theme, f, indent=2)

        return path

    def list_themes(self):
        """List available themes.

        Returns:
            List of theme names
        """
        themes = list(BUILTIN_THEMES.keys())

        if self._themes_dir and os.path.exists(self._themes_dir):
            for f in os.listdir(self._themes_dir):
                if f.endswith('.json'):
                    themes.append(f[:-5])

        return sorted(set(themes))

    def get_palette(self, name=None):
        """Get a color palette by name.

        Args:
            name: Palette name, or None to get current theme's palette

        Returns:
            Color palette dict
        """
        if name is None:
            if self._current_theme and 'palette' in self._current_theme:
                name = self._current_theme['palette']
            else:
                name = 'default'

        if name in COLOR_PALETTES:
            return COLOR_PALETTES[name].copy()

        raise ValueError(f"Palette '{name}' not found")

    def get_color(self, variant, palette_name=None):
        """Get a specific color from a palette.

        Args:
            variant: Color variant (primary, secondary, success, warning, danger, etc.)
            palette_name: Palette name, or None for current theme's palette

        Returns:
            Hex color string
        """
        palette = self.get_palette(palette_name)
        if variant not in palette:
            raise ValueError(f"Color variant '{variant}' not in palette")
        return palette[variant]

    def build_box_style(self, variant='primary', palette_name=None, font_size=9, bold=False):
        """Build a box style string from palette variant.

        Args:
            variant: Color variant (primary, secondary, success, warning, danger)
            palette_name: Palette name, or None for current theme
            font_size: Font size
            bold: Whether text should be bold

        Returns:
            Style string
        """
        palette = self.get_palette(palette_name)
        theme = self._current_theme or BUILTIN_THEMES.get('medical', {})
        font_family = theme.get('font_family', 'Arial')

        fill_color = palette.get(variant, palette.get('primary', '#FFFFFF'))
        stroke_color = palette.get('stroke', '#333333')
        text_color = palette.get('text', '#000000')

        style_parts = [
            'rounded=0',
            'whiteSpace=wrap',
            'html=1',
            f'fillColor={fill_color}',
            f'strokeColor={stroke_color}',
            'strokeWidth=1.5',
            f'fontFamily={font_family}',
            f'fontColor={text_color}',
            f'fontSize={font_size}',
        ]
        if bold:
            style_parts.append('fontStyle=1')

        return ';'.join(style_parts) + ';'

    def build_lane_label_style(self, variant='primary', palette_name=None, font_size=10):
        """Build a lane label style (bold, centered).

        Args:
            variant: Color variant
            palette_name: Palette name
            font_size: Font size

        Returns:
            Style string
        """
        palette = self.get_palette(palette_name)
        theme = self._current_theme or BUILTIN_THEMES.get('medical', {})
        font_family = theme.get('font_family', 'Arial')

        fill_color = palette.get(variant, palette.get('primary', '#FFFFFF'))
        stroke_color = palette.get('stroke', '#333333')
        text_color = palette.get('text', '#000000')

        return (f"rounded=0;whiteSpace=wrap;html=1;fillColor={fill_color};"
                f"strokeColor={stroke_color};strokeWidth=1.5;"
                f"fontFamily={font_family};fontColor={text_color};fontSize={font_size};"
                f"fontStyle=1;verticalAlign=middle;align=center;")

    def build_arrow_style(self, style_type='solid', palette_name=None):
        """Build an arrow style.

        Args:
            style_type: 'solid', 'dashed', or 'thick'
            palette_name: Palette name

        Returns:
            Style string
        """
        palette = self.get_palette(palette_name)
        stroke_color = palette.get('stroke', '#333333')

        base = (f"edgeStyle=none;rounded=0;html=1;endArrow=classic;endFill=1;"
                f"strokeColor={stroke_color};")

        if style_type == 'dashed':
            return base + "strokeWidth=1.5;dashed=1;dashPattern=8 8;"
        elif style_type == 'thick':
            return base + "strokeWidth=2.5;"
        else:  # solid
            return base + "strokeWidth=2;"

    def list_palettes(self):
        """List available color palettes.

        Returns:
            List of palette names
        """
        return list(COLOR_PALETTES.keys())
