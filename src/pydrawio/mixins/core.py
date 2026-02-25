"""CoreMixin - Basic draw.io diagram operations: create, open, save."""

from lxml import etree
import os


class CoreMixin:
    """Mixin providing core diagram operations."""

    def __init__(self):
        """Initialize with no diagram loaded."""
        self.tree = None
        self.root = None
        self._path = None
        self._next_id = 2  # 0 and 1 are reserved

    def create(self, name="Page-1"):
        """Create a new blank draw.io diagram.

        Args:
            name: Name for the diagram page

        Returns:
            self for method chaining
        """
        xml_template = f'''<?xml version="1.0" encoding="UTF-8"?>
<mxfile host="draw.io" modified="2024-01-01T00:00:00.000Z" agent="drawio-toolkit" version="1.0">
  <diagram name="{name}" id="diagram-1">
    <mxGraphModel dx="1000" dy="600" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="850" pageHeight="1100" math="0" shadow="0">
      <root>
        <mxCell id="0"/>
        <mxCell id="1" parent="0"/>
      </root>
    </mxGraphModel>
  </diagram>
</mxfile>'''
        self.tree = etree.fromstring(xml_template.encode())
        self.root = self.tree.find('.//root')
        self._path = None
        self._next_id = 2
        return self

    def open(self, path):
        """Open an existing draw.io diagram.

        Args:
            path: Path to .drawio file

        Returns:
            self for method chaining
        """
        with open(path, 'rb') as f:
            self.tree = etree.parse(f).getroot()
        self.root = self.tree.find('.//root')
        self._path = path

        # Find highest existing ID to avoid collisions
        max_id = 1
        for cell in self.root.findall('.//mxCell'):
            cell_id = cell.get('id', '')
            if cell_id.isdigit():
                max_id = max(max_id, int(cell_id))
        self._next_id = max_id + 1
        return self

    def save(self, path=None):
        """Save the diagram.

        Args:
            path: Output path (optional, uses original path if not provided)

        Returns:
            self for method chaining

        Raises:
            ValueError: If no path provided and no original path exists
        """
        if path is None:
            if self._path is None:
                raise ValueError("No path specified and no original path exists")
            path = self._path

        xml_str = etree.tostring(self.tree, pretty_print=True,
                                  xml_declaration=True, encoding='UTF-8')
        with open(path, 'wb') as f:
            f.write(xml_str)
        self._path = path
        return self

    def get_element(self, element_id):
        """Get an element (mxCell) by ID.

        Args:
            element_id: The ID of the element to find

        Returns:
            lxml Element or None if not found
        """
        if self.root is None:
            return None
        for cell in self.root.findall('.//mxCell'):
            if cell.get('id') == str(element_id):
                return cell
        return None

    def list_elements(self):
        """List all element IDs in the diagram.

        Returns:
            List of element IDs (excluding 0 and 1)
        """
        if self.root is None:
            return []
        elements = []
        for cell in self.root.findall('.//mxCell'):
            cell_id = cell.get('id')
            if cell_id and cell_id not in ('0', '1'):
                elements.append(cell_id)
        return elements

    def _generate_id(self):
        """Generate a unique ID for a new element."""
        new_id = str(self._next_id)
        self._next_id += 1
        return new_id

    def print_summary(self):
        """Print a summary of the diagram to stdout.

        Returns:
            self for method chaining
        """
        if self.root is None:
            print("(no diagram loaded)")
            return self

        elements = self.list_elements()
        vertices = []
        edges = []

        for elem_id in elements:
            cell = self.get_element(elem_id)
            if cell is not None:
                if cell.get('edge') == '1':
                    edges.append(elem_id)
                elif cell.get('vertex') == '1':
                    vertices.append(elem_id)

        print("=" * 50)
        print("DRAW.IO DIAGRAM SUMMARY")
        print("=" * 50)
        print(f"File: {self._path or '(unsaved)'}")
        print(f"Total elements: {len(elements)}")
        print(f"  - Vertices (boxes): {len(vertices)}")
        print(f"  - Edges (arrows): {len(edges)}")
        print("-" * 50)

        if vertices:
            print("\nVertices:")
            for v_id in vertices[:10]:  # Show first 10
                cell = self.get_element(v_id)
                label = cell.get('value', '')[:30]
                geom = cell.find('mxGeometry')
                if geom is not None:
                    x, y = geom.get('x', '?'), geom.get('y', '?')
                    print(f"  {v_id}: '{label}' at ({x}, {y})")
                else:
                    print(f"  {v_id}: '{label}'")
            if len(vertices) > 10:
                print(f"  ... and {len(vertices) - 10} more")

        if edges:
            print("\nEdges:")
            for e_id in edges[:10]:
                cell = self.get_element(e_id)
                src = cell.get('source', '?')
                tgt = cell.get('target', '?')
                label = cell.get('value', '')
                print(f"  {e_id}: {src} → {tgt} {f'({label})' if label else ''}")
            if len(edges) > 10:
                print(f"  ... and {len(edges) - 10} more")

        print("=" * 50)
        return self
