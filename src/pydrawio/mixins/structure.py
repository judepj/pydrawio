"""StructureMixin - Read and analyze draw.io diagram structure."""

import json


class StructureMixin:
    """Mixin providing structure reading and analysis operations."""

    def get_element_info(self, element_id):
        """Get detailed information about an element.

        Args:
            element_id: ID of the element

        Returns:
            dict: Element info with keys:
                - id: Element ID
                - type: 'vertex' (box), 'edge' (arrow), or 'unknown'
                - label: Text label/value
                - x, y, width, height: Position and size (for vertices)
                - source, target: Connected elements (for edges)
                - style: Parsed style dict
        """
        cell = self.get_element(element_id)
        if cell is None:
            return None

        info = {
            'id': element_id,
            'label': cell.get('value', ''),
            'style': self._parse_style(cell.get('style', ''))
        }

        # Determine type
        if cell.get('edge') == '1':
            info['type'] = 'edge'
            info['source'] = cell.get('source')
            info['target'] = cell.get('target')
        elif cell.get('vertex') == '1':
            info['type'] = 'vertex'
            geom = cell.find('mxGeometry')
            if geom is not None:
                info['x'] = float(geom.get('x', 0))
                info['y'] = float(geom.get('y', 0))
                info['width'] = float(geom.get('width', 0))
                info['height'] = float(geom.get('height', 0))
        else:
            info['type'] = 'unknown'

        return info

    def get_diagram_inventory(self):
        """Get complete inventory of all elements in the diagram.

        Returns:
            dict: Inventory with keys:
                - element_count: Total elements
                - vertices: List of vertex info dicts
                - edges: List of edge info dicts
        """
        elements = self.list_elements()

        vertices = []
        edges = []

        for elem_id in elements:
            info = self.get_element_info(elem_id)
            if info:
                if info['type'] == 'vertex':
                    vertices.append(info)
                elif info['type'] == 'edge':
                    edges.append(info)

        return {
            'element_count': len(elements),
            'vertex_count': len(vertices),
            'edge_count': len(edges),
            'vertices': vertices,
            'edges': edges
        }

    def get_connections(self):
        """Get all connections (edges) in the diagram.

        Returns:
            list: List of tuples (source_id, target_id, edge_id, label)
        """
        connections = []
        for elem_id in self.list_elements():
            cell = self.get_element(elem_id)
            if cell is not None and cell.get('edge') == '1':
                source = cell.get('source')
                target = cell.get('target')
                label = cell.get('value', '')
                if source and target:
                    connections.append((source, target, elem_id, label))
        return connections

    def find_elements_by_label(self, label, partial=True):
        """Find elements by their label text.

        Args:
            label: Label text to search for
            partial: If True, match partial labels

        Returns:
            list: List of element IDs matching the label
        """
        matches = []
        for elem_id in self.list_elements():
            cell = self.get_element(elem_id)
            if cell is not None:
                elem_label = cell.get('value', '')
                if partial and label.lower() in elem_label.lower():
                    matches.append(elem_id)
                elif not partial and label == elem_label:
                    matches.append(elem_id)
        return matches

    def find_elements_in_region(self, x1, y1, x2, y2):
        """Find vertices within a rectangular region.

        Args:
            x1, y1: Top-left corner
            x2, y2: Bottom-right corner

        Returns:
            list: List of element IDs in the region
        """
        matches = []
        for elem_id in self.list_elements():
            info = self.get_element_info(elem_id)
            if info and info['type'] == 'vertex':
                ex, ey = info.get('x', 0), info.get('y', 0)
                if x1 <= ex <= x2 and y1 <= ey <= y2:
                    matches.append(elem_id)
        return matches

    def export_inventory_json(self, path):
        """Export diagram inventory to JSON file.

        Args:
            path: Output file path

        Returns:
            self for method chaining
        """
        inventory = self.get_diagram_inventory()
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(inventory, f, indent=2)
        return self

    def to_drd(self):
        """Convert diagram to DRD (Diagram Representation Document) format.

        Returns:
            dict: DRD structure that can be used to recreate the diagram
        """
        inventory = self.get_diagram_inventory()

        drd = {
            'version': '1.0',
            'type': 'diagram',
            'boxes': [],
            'arrows': [],
            'metadata': {
                'source_file': self._path,
                'vertex_count': inventory['vertex_count'],
                'edge_count': inventory['edge_count']
            }
        }

        # Convert vertices to boxes
        for v in inventory['vertices']:
            box = {
                'id': v['id'],
                'label': v['label'],
                'x': v.get('x', 0),
                'y': v.get('y', 0),
                'width': v.get('width', 100),
                'height': v.get('height', 60),
                'style': v.get('style', {})
            }
            drd['boxes'].append(box)

        # Convert edges to arrows
        for e in inventory['edges']:
            arrow = {
                'id': e['id'],
                'label': e['label'],
                'source': e.get('source'),
                'target': e.get('target'),
                'style': e.get('style', {})
            }
            drd['arrows'].append(arrow)

        return drd

    def export_drd(self, path):
        """Export diagram to DRD JSON file.

        Args:
            path: Output file path

        Returns:
            self for method chaining
        """
        drd = self.to_drd()
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(drd, f, indent=2)
        return self

    def load_from_drd(self, drd):
        """Load/recreate diagram from DRD.

        Args:
            drd: DRD dict (or path to JSON file)

        Returns:
            self for method chaining
        """
        if isinstance(drd, str):
            with open(drd, 'r') as f:
                drd = json.load(f)

        # Create new diagram if none exists
        if self.root is None:
            self.create()

        # Create boxes
        for box in drd.get('boxes', []):
            self.add_box(
                box.get('id'),
                box.get('x', 0),
                box.get('y', 0),
                box.get('width', 100),
                box.get('height', 60),
                box.get('label', ''),
                box.get('style')
            )

        # Create arrows
        for arrow in drd.get('arrows', []):
            style = arrow.get('style', {})
            if style.get('dashed') == '1':
                self.add_dashed_arrow(
                    arrow.get('id'),
                    arrow.get('source'),
                    arrow.get('target'),
                    arrow.get('label', '')
                )
            else:
                self.add_arrow(
                    arrow.get('id'),
                    arrow.get('source'),
                    arrow.get('target'),
                    arrow.get('label', '')
                )

        return self

    def analyze_template(self):
        """Analyze the current diagram as a template.

        Returns:
            dict: Template analysis with:
                - layout: Detected layout type (vertical, horizontal, grid)
                - color_scheme: Extracted colors
                - box_styles: Unique box styles
                - arrow_styles: Unique arrow styles
        """
        inventory = self.get_diagram_inventory()

        # Analyze layout
        xs = [v['x'] for v in inventory['vertices'] if 'x' in v]
        ys = [v['y'] for v in inventory['vertices'] if 'y' in v]

        layout = 'unknown'
        if xs and ys:
            x_spread = max(xs) - min(xs) if xs else 0
            y_spread = max(ys) - min(ys) if ys else 0
            if x_spread > y_spread * 1.5:
                layout = 'horizontal'
            elif y_spread > x_spread * 1.5:
                layout = 'vertical'
            else:
                layout = 'mixed'

        # Extract colors
        colors = set()
        for v in inventory['vertices']:
            style = v.get('style', {})
            if 'fillColor' in style:
                colors.add(style['fillColor'])
            if 'strokeColor' in style:
                colors.add(style['strokeColor'])

        # Extract unique styles
        box_styles = []
        seen_styles = set()
        for v in inventory['vertices']:
            style = v.get('style', {})
            style_key = tuple(sorted(style.items()))
            if style_key not in seen_styles:
                seen_styles.add(style_key)
                box_styles.append(style)

        arrow_styles = []
        seen_arrow_styles = set()
        for e in inventory['edges']:
            style = e.get('style', {})
            style_key = tuple(sorted(style.items()))
            if style_key not in seen_arrow_styles:
                seen_arrow_styles.add(style_key)
                arrow_styles.append(style)

        return {
            'layout': layout,
            'color_scheme': list(colors),
            'box_styles': box_styles,
            'arrow_styles': arrow_styles,
            'vertex_count': inventory['vertex_count'],
            'edge_count': inventory['edge_count']
        }
