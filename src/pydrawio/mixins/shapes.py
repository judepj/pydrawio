"""ShapesMixin - Add, move, resize, delete shapes in draw.io diagrams."""

from lxml import etree


class ShapesMixin:
    """Mixin providing shape manipulation operations."""

    def add_box(self, element_id=None, x=0, y=0, width=120, height=60,
                label="", style=None):
        """Add a rectangular box to the diagram.

        Args:
            element_id: ID for the new element (auto-generated if None)
            x: X position
            y: Y position
            width: Box width
            height: Box height
            label: Text label for the box
            style: Style dict or string (optional)

        Returns:
            The element ID of the created box
        """
        if self.root is None:
            raise ValueError("No diagram loaded. Call create() or open() first.")

        if element_id is None:
            element_id = self._generate_id()

        # Default style
        default_style = "rounded=0;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#404040;strokeWidth=1.5;"

        if style:
            if isinstance(style, dict):
                style_str = ";".join(f"{k}={v}" for k, v in style.items()) + ";"
            else:
                style_str = style
        else:
            style_str = default_style

        # Create mxCell element
        cell = etree.SubElement(self.root, 'mxCell')
        cell.set('id', str(element_id))
        cell.set('value', label)
        cell.set('style', style_str)
        cell.set('vertex', '1')
        cell.set('parent', '1')

        # Create geometry
        geom = etree.SubElement(cell, 'mxGeometry')
        geom.set('x', str(x))
        geom.set('y', str(y))
        geom.set('width', str(width))
        geom.set('height', str(height))
        geom.set('as', 'geometry')

        return element_id

    def move_element(self, element_id, x, y):
        """Move an element to a new position.

        Args:
            element_id: ID of the element to move
            x: New X position
            y: New Y position

        Returns:
            self for method chaining
        """
        cell = self.get_element(element_id)
        if cell is None:
            raise ValueError(f"Element '{element_id}' not found")

        geom = cell.find('mxGeometry')
        if geom is None:
            geom = etree.SubElement(cell, 'mxGeometry')
            geom.set('as', 'geometry')

        geom.set('x', str(x))
        geom.set('y', str(y))
        return self

    def resize_element(self, element_id, width, height):
        """Resize an element.

        Args:
            element_id: ID of the element to resize
            width: New width
            height: New height

        Returns:
            self for method chaining
        """
        cell = self.get_element(element_id)
        if cell is None:
            raise ValueError(f"Element '{element_id}' not found")

        geom = cell.find('mxGeometry')
        if geom is None:
            geom = etree.SubElement(cell, 'mxGeometry')
            geom.set('as', 'geometry')

        geom.set('width', str(width))
        geom.set('height', str(height))
        return self

    def delete_element(self, element_id):
        """Delete an element from the diagram.

        Args:
            element_id: ID of the element to delete

        Returns:
            self for method chaining
        """
        cell = self.get_element(element_id)
        if cell is None:
            raise ValueError(f"Element '{element_id}' not found")

        self.root.remove(cell)
        return self

    def add_sub_box(self, parent_id, label="", offset_y=0, width=None,
                    height=20, style=None):
        """Add a sub-box inside a parent box.

        Args:
            parent_id: ID of the parent box
            label: Text label for the sub-box
            offset_y: Y offset from top of parent (inside)
            width: Width (defaults to parent width - 10)
            height: Height of sub-box
            style: Style dict or string (optional)

        Returns:
            The element ID of the created sub-box
        """
        parent = self.get_element(parent_id)
        if parent is None:
            raise ValueError(f"Parent element '{parent_id}' not found")

        parent_geom = parent.find('mxGeometry')
        if parent_geom is None:
            raise ValueError(f"Parent element '{parent_id}' has no geometry")

        parent_x = float(parent_geom.get('x', 0))
        parent_y = float(parent_geom.get('y', 0))
        parent_width = float(parent_geom.get('width', 120))

        if width is None:
            width = parent_width - 10

        # Default sub-box style
        default_style = {
            'rounded': '0',
            'whiteSpace': 'wrap',
            'html': '1',
            'fillColor': '#F5F5F5',
            'strokeColor': '#666666',
            'strokeWidth': '1',
            'fontSize': '8',
            'fontFamily': 'Times New Roman',
            'fontColor': '#404040'
        }

        if style:
            if isinstance(style, dict):
                default_style.update(style)
            style_str = ";".join(f"{k}={v}" for k, v in default_style.items()) + ";"
        else:
            style_str = ";".join(f"{k}={v}" for k, v in default_style.items()) + ";"

        sub_id = self._generate_id()
        x = parent_x + 5
        y = parent_y + offset_y

        return self.add_box(sub_id, x, y, width, height, label, style_str)

    def get_element_bounds(self, element_id):
        """Get the bounding box of an element.

        Args:
            element_id: ID of the element

        Returns:
            Dict with x, y, width, height or None if not found
        """
        cell = self.get_element(element_id)
        if cell is None:
            return None

        geom = cell.find('mxGeometry')
        if geom is None:
            return None

        return {
            'x': float(geom.get('x', 0)),
            'y': float(geom.get('y', 0)),
            'width': float(geom.get('width', 0)),
            'height': float(geom.get('height', 0))
        }
