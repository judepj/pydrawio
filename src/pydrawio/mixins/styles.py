"""StylesMixin - Style manipulation for draw.io elements."""


class StylesMixin:
    """Mixin providing style operations."""

    def _parse_style(self, style_str):
        """Parse a style string into a dict."""
        style_dict = {}
        for part in style_str.split(';'):
            if '=' in part:
                k, v = part.split('=', 1)
                style_dict[k] = v
        return style_dict

    def _build_style(self, style_dict):
        """Build a style string from a dict."""
        return ";".join(f"{k}={v}" for k, v in style_dict.items()) + ";"

    def get_style(self, element_id):
        """Get the style of an element as a dict.

        Args:
            element_id: ID of the element

        Returns:
            Dict of style properties or None if not found
        """
        cell = self.get_element(element_id)
        if cell is None:
            return None
        return self._parse_style(cell.get('style', ''))

    def set_style(self, element_id, style_dict):
        """Set the complete style of an element.

        Args:
            element_id: ID of the element
            style_dict: Dict of style properties

        Returns:
            self for method chaining
        """
        cell = self.get_element(element_id)
        if cell is None:
            raise ValueError(f"Element '{element_id}' not found")
        cell.set('style', self._build_style(style_dict))
        return self

    def update_style(self, element_id, **kwargs):
        """Update specific style properties of an element.

        Args:
            element_id: ID of the element
            **kwargs: Style properties to update

        Returns:
            self for method chaining
        """
        style = self.get_style(element_id)
        if style is None:
            raise ValueError(f"Element '{element_id}' not found")
        style.update(kwargs)
        return self.set_style(element_id, style)

    def set_fill_color(self, element_id, color):
        """Set the fill color of an element.

        Args:
            element_id: ID of the element
            color: Hex color (e.g., '#FF0000' or 'FF0000')

        Returns:
            self for method chaining
        """
        if not color.startswith('#'):
            color = '#' + color
        return self.update_style(element_id, fillColor=color)

    def set_stroke(self, element_id, color=None, width=None):
        """Set the stroke (border) of an element.

        Args:
            element_id: ID of the element
            color: Stroke color (hex)
            width: Stroke width

        Returns:
            self for method chaining
        """
        updates = {}
        if color:
            if not color.startswith('#'):
                color = '#' + color
            updates['strokeColor'] = color
        if width is not None:
            updates['strokeWidth'] = str(width)
        return self.update_style(element_id, **updates)

    def set_dashed(self, element_id, pattern="8 8"):
        """Make an element's border dashed.

        Args:
            element_id: ID of the element
            pattern: Dash pattern (e.g., "8 8" for regular dashes)

        Returns:
            self for method chaining
        """
        return self.update_style(element_id, dashed='1', dashPattern=pattern)

    def set_solid(self, element_id):
        """Make an element's border solid (remove dashing).

        Args:
            element_id: ID of the element

        Returns:
            self for method chaining
        """
        style = self.get_style(element_id)
        if style is None:
            raise ValueError(f"Element '{element_id}' not found")
        style.pop('dashed', None)
        style.pop('dashPattern', None)
        return self.set_style(element_id, style)

    def set_font(self, element_id, family=None, size=None, bold=None, color=None):
        """Set font properties of an element.

        Args:
            element_id: ID of the element
            family: Font family (e.g., 'Times New Roman', 'Arial')
            size: Font size
            bold: True for bold
            color: Font color (hex)

        Returns:
            self for method chaining
        """
        updates = {}
        if family:
            updates['fontFamily'] = family
        if size is not None:
            updates['fontSize'] = str(size)
        if bold is not None:
            updates['fontStyle'] = '1' if bold else '0'
        if color:
            if not color.startswith('#'):
                color = '#' + color
            updates['fontColor'] = color
        return self.update_style(element_id, **updates)

    def set_rounded(self, element_id, rounded=True, radius=None):
        """Set whether an element has rounded corners.

        Args:
            element_id: ID of the element
            rounded: True for rounded, False for square
            radius: Corner radius (optional)

        Returns:
            self for method chaining
        """
        updates = {'rounded': '1' if rounded else '0'}
        if radius is not None:
            updates['arcSize'] = str(radius)
        return self.update_style(element_id, **updates)

    def set_opacity(self, element_id, opacity):
        """Set the opacity of an element.

        Args:
            element_id: ID of the element
            opacity: Opacity value (0-100)

        Returns:
            self for method chaining
        """
        return self.update_style(element_id, opacity=str(opacity))

    def set_shadow(self, element_id, shadow=True):
        """Set whether an element has a shadow.

        Args:
            element_id: ID of the element
            shadow: True for shadow, False to remove

        Returns:
            self for method chaining
        """
        return self.update_style(element_id, shadow='1' if shadow else '0')

    def copy_style_from(self, source_id, target_id):
        """Copy style from one element to another.

        Args:
            source_id: Element to copy style FROM
            target_id: Element to apply style TO

        Returns:
            self for method chaining
        """
        source_style = self.get_style(source_id)
        if source_style is None:
            raise ValueError(f"Source element '{source_id}' not found")
        return self.set_style(target_id, source_style)

    def copy_style_from_file(self, file_path, source_element_id, target_id):
        """Copy style from an element in another draw.io file.

        Args:
            file_path: Path to the source draw.io file
            source_element_id: ID of the element in source file
            target_id: Element in current diagram to apply style TO

        Returns:
            self for method chaining

        Example:
            editor.copy_style_from_file(
                'my_diagram.drawio',
                'source_box',
                'new_box'
            )
        """
        from lxml import etree

        # Parse the source file
        source_tree = etree.parse(file_path)
        source_root = source_tree.getroot()

        # Find the source element
        source_cell = source_root.find(f".//mxCell[@id='{source_element_id}']")
        if source_cell is None:
            raise ValueError(f"Element '{source_element_id}' not found in {file_path}")

        # Extract and apply style
        source_style = self._parse_style(source_cell.get('style', ''))
        return self.set_style(target_id, source_style)

    def extract_style_palette(self, element_ids=None):
        """Extract all unique styles from diagram as a reusable palette.

        Args:
            element_ids: List of element IDs to include, or None for all

        Returns:
            dict: {
                'box_styles': [style_dict, ...],
                'arrow_styles': [style_dict, ...],
                'style_map': {element_id: {'type': 'box'/'arrow', 'index': N}}
            }
        """
        if element_ids is None:
            element_ids = self.list_elements()

        box_styles = []
        arrow_styles = []
        style_map = {}
        seen_box_styles = {}
        seen_arrow_styles = {}

        for elem_id in element_ids:
            cell = self.get_element(elem_id)
            if cell is None:
                continue

            style = self.get_style(elem_id)
            if not style:
                continue

            # Convert style to hashable form for deduplication
            style_key = tuple(sorted(style.items()))

            if cell.get('edge') == '1':
                if style_key not in seen_arrow_styles:
                    seen_arrow_styles[style_key] = len(arrow_styles)
                    arrow_styles.append(style)
                style_map[elem_id] = {'type': 'arrow', 'index': seen_arrow_styles[style_key]}
            elif cell.get('vertex') == '1':
                if style_key not in seen_box_styles:
                    seen_box_styles[style_key] = len(box_styles)
                    box_styles.append(style)
                style_map[elem_id] = {'type': 'box', 'index': seen_box_styles[style_key]}

        return {
            'box_styles': box_styles,
            'arrow_styles': arrow_styles,
            'style_map': style_map
        }

    def apply_style_palette(self, palette, mapping):
        """Apply extracted palette to elements.

        Args:
            palette: From extract_style_palette()
            mapping: {element_id: ('box'/'arrow', index)} or {element_id: index}
                     If just index, uses 'box' type

        Returns:
            self for method chaining

        Example:
            palette = editor.extract_style_palette()
            editor.apply_style_palette(palette, {
                'new_box1': 0,  # Uses box_styles[0]
                'new_box2': ('box', 1),  # Uses box_styles[1]
                'new_arrow': ('arrow', 0)  # Uses arrow_styles[0]
            })
        """
        for elem_id, style_ref in mapping.items():
            if isinstance(style_ref, tuple):
                style_type, index = style_ref
            else:
                style_type, index = 'box', style_ref

            if style_type == 'box':
                styles = palette.get('box_styles', [])
            else:
                styles = palette.get('arrow_styles', [])

            if 0 <= index < len(styles):
                self.set_style(elem_id, styles[index])

        return self

    def extract_style_from_file(self, file_path):
        """Extract style palette from another draw.io file.

        Args:
            file_path: Path to the draw.io file

        Returns:
            Style palette dict (same as extract_style_palette)
        """
        from lxml import etree

        # Parse the source file
        source_tree = etree.parse(file_path)
        source_root = source_tree.getroot()

        box_styles = []
        arrow_styles = []
        seen_box_styles = {}
        seen_arrow_styles = {}

        # Find all mxCell elements
        for cell in source_root.findall('.//mxCell'):
            style_str = cell.get('style', '')
            if not style_str:
                continue

            style = self._parse_style(style_str)
            style_key = tuple(sorted(style.items()))

            if cell.get('edge') == '1':
                if style_key not in seen_arrow_styles:
                    seen_arrow_styles[style_key] = len(arrow_styles)
                    arrow_styles.append(style)
            elif cell.get('vertex') == '1':
                if style_key not in seen_box_styles:
                    seen_box_styles[style_key] = len(box_styles)
                    box_styles.append(style)

        return {
            'box_styles': box_styles,
            'arrow_styles': arrow_styles
        }
