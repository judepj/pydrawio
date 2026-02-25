"""ArrowsMixin - Add and configure arrows/edges in draw.io diagrams."""

from lxml import etree


class ArrowsMixin:
    """Mixin providing arrow/edge operations."""

    def add_arrow(self, element_id=None, source_id=None, target_id=None,
                  label="", style=None):
        """Add an arrow connecting two elements.

        Args:
            element_id: ID for the new arrow (auto-generated if None)
            source_id: ID of the source element
            target_id: ID of the target element
            label: Text label for the arrow
            style: Style dict or string (optional)

        Returns:
            The element ID of the created arrow
        """
        if self.root is None:
            raise ValueError("No diagram loaded. Call create() or open() first.")

        if element_id is None:
            element_id = self._generate_id()

        # Default arrow style
        default_style = (
            "edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;"
            "jettySize=auto;html=1;endArrow=classic;endFill=1;"
            "strokeWidth=2;strokeColor=#404040;"
        )

        if style:
            if isinstance(style, dict):
                style_str = ";".join(f"{k}={v}" for k, v in style.items()) + ";"
            else:
                style_str = style
        else:
            style_str = default_style

        # Create mxCell element for edge
        cell = etree.SubElement(self.root, 'mxCell')
        cell.set('id', str(element_id))
        cell.set('value', label)
        cell.set('style', style_str)
        cell.set('edge', '1')
        cell.set('parent', '1')

        if source_id:
            cell.set('source', str(source_id))
        if target_id:
            cell.set('target', str(target_id))

        # Create geometry for edge
        geom = etree.SubElement(cell, 'mxGeometry')
        geom.set('relative', '1')
        geom.set('as', 'geometry')

        return element_id

    def add_dashed_arrow(self, element_id=None, source_id=None, target_id=None,
                         label="", dash_pattern="8 8", style=None):
        """Add a dashed arrow connecting two elements.

        Args:
            element_id: ID for the new arrow (auto-generated if None)
            source_id: ID of the source element
            target_id: ID of the target element
            label: Text label for the arrow
            dash_pattern: Dash pattern (default "8 8")
            style: Additional style dict (optional)

        Returns:
            The element ID of the created arrow
        """
        # Build dashed style
        dashed_style = {
            'edgeStyle': 'orthogonalEdgeStyle',
            'rounded': '0',
            'orthogonalLoop': '1',
            'jettySize': 'auto',
            'html': '1',
            'endArrow': 'classic',
            'endFill': '1',
            'strokeWidth': '1.5',
            'strokeColor': '#404040',
            'dashed': '1',
            'dashPattern': dash_pattern
        }

        if style:
            dashed_style.update(style)

        return self.add_arrow(element_id, source_id, target_id, label, dashed_style)

    def set_connection_points(self, element_id, exit_x=None, exit_y=None,
                               entry_x=None, entry_y=None):
        """Set connection points for an arrow.

        Args:
            element_id: ID of the arrow
            exit_x: Exit X (0-1, where 0=left, 0.5=center, 1=right)
            exit_y: Exit Y (0-1, where 0=top, 0.5=center, 1=bottom)
            entry_x: Entry X (0-1)
            entry_y: Entry Y (0-1)

        Returns:
            self for method chaining
        """
        cell = self.get_element(element_id)
        if cell is None:
            raise ValueError(f"Element '{element_id}' not found")

        style = cell.get('style', '')

        # Parse existing style
        style_parts = {}
        for part in style.split(';'):
            if '=' in part:
                k, v = part.split('=', 1)
                style_parts[k] = v

        # Update connection points
        if exit_x is not None:
            style_parts['exitX'] = str(exit_x)
            style_parts['exitDx'] = '0'
            style_parts['exitDy'] = '0'
        if exit_y is not None:
            style_parts['exitY'] = str(exit_y)
        if entry_x is not None:
            style_parts['entryX'] = str(entry_x)
            style_parts['entryDx'] = '0'
            style_parts['entryDy'] = '0'
        if entry_y is not None:
            style_parts['entryY'] = str(entry_y)

        # Rebuild style string
        new_style = ";".join(f"{k}={v}" for k, v in style_parts.items()) + ";"
        cell.set('style', new_style)
        return self

    def set_arrow_style(self, element_id, edge_style='orthogonal'):
        """Set the arrow routing style.

        Args:
            element_id: ID of the arrow
            edge_style: 'orthogonal', 'curved', 'straight', or 'entity'

        Returns:
            self for method chaining
        """
        cell = self.get_element(element_id)
        if cell is None:
            raise ValueError(f"Element '{element_id}' not found")

        style_map = {
            'orthogonal': 'orthogonalEdgeStyle',
            'curved': 'curved=1',
            'straight': 'straight=1',
            'entity': 'entityRelationEdgeStyle'
        }

        style = cell.get('style', '')
        style_parts = {}
        for part in style.split(';'):
            if '=' in part:
                k, v = part.split('=', 1)
                style_parts[k] = v

        # Remove old edge styles
        for key in ['edgeStyle', 'curved', 'straight']:
            style_parts.pop(key, None)

        # Add new style
        if edge_style in style_map:
            if '=' in style_map[edge_style]:
                k, v = style_map[edge_style].split('=')
                style_parts[k] = v
            else:
                style_parts['edgeStyle'] = style_map[edge_style]

        new_style = ";".join(f"{k}={v}" for k, v in style_parts.items()) + ";"
        cell.set('style', new_style)
        return self

    def add_waypoints(self, element_id, points):
        """Add waypoints to an arrow for custom routing.

        Args:
            element_id: ID of the arrow
            points: List of (x, y) tuples for waypoints

        Returns:
            self for method chaining
        """
        cell = self.get_element(element_id)
        if cell is None:
            raise ValueError(f"Element '{element_id}' not found")

        geom = cell.find('mxGeometry')
        if geom is None:
            geom = etree.SubElement(cell, 'mxGeometry')
            geom.set('relative', '1')
            geom.set('as', 'geometry')

        # Create Array element for points
        array = geom.find('Array')
        if array is None:
            array = etree.SubElement(geom, 'Array')
            array.set('as', 'points')
        else:
            # Clear existing points
            for child in list(array):
                array.remove(child)

        # Add waypoints
        for x, y in points:
            point = etree.SubElement(array, 'mxPoint')
            point.set('x', str(x))
            point.set('y', str(y))

        return self
