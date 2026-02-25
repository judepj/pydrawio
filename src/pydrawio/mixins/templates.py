"""TemplatesMixin - Template-based diagram generation for draw.io."""

import json
import os


# Built-in templates
BUILTIN_TEMPLATES = {
    'flowchart_vertical': {
        'name': 'Vertical Flowchart',
        'description': 'Simple vertical flowchart with sequential steps',
        'parameters': {
            'steps': {'type': 'list', 'description': 'List of step labels'},
            'theme': {'type': 'string', 'default': 'minimal'}
        },
        'layout': {
            'direction': 'vertical',
            'spacing': 70,
            'start_x': 50,
            'start_y': 50
        },
        'box_defaults': {
            'width': 120,
            'height': 60
        }
    },
    'flowchart_horizontal': {
        'name': 'Horizontal Flowchart',
        'description': 'Horizontal flowchart with left-to-right flow',
        'parameters': {
            'steps': {'type': 'list', 'description': 'List of step labels'},
            'theme': {'type': 'string', 'default': 'minimal'}
        },
        'layout': {
            'direction': 'horizontal',
            'spacing': 140,
            'start_x': 50,
            'start_y': 50
        },
        'box_defaults': {
            'width': 120,
            'height': 60
        }
    },
    'timeline_horizontal': {
        'name': 'Horizontal Timeline',
        'description': 'Timeline with phases arranged horizontally',
        'parameters': {
            'phases': {'type': 'list', 'description': 'List of phase dicts with label and optional sub_items'},
            'theme': {'type': 'string', 'default': 'medical'}
        },
        'layout': {
            'direction': 'horizontal',
            'spacing': 130,
            'start_x': 50,
            'start_y': 80
        },
        'box_defaults': {
            'width': 110,
            'height': 125
        }
    },
    'architecture_3tier': {
        'name': '3-Tier Architecture',
        'description': 'Classic 3-tier architecture diagram (presentation, logic, data)',
        'parameters': {
            'layers': {'type': 'list', 'description': 'List of layer dicts with label and components'},
            'theme': {'type': 'string', 'default': 'tech'}
        },
        'layout': {
            'direction': 'vertical',
            'spacing': 100,
            'start_x': 50,
            'start_y': 50,
            'layer_width': 400
        },
        'box_defaults': {
            'width': 400,
            'height': 80
        }
    },
    'decision_tree': {
        'name': 'Decision Tree',
        'description': 'Binary decision tree with YES/NO branches',
        'parameters': {
            'root': {'type': 'dict', 'description': 'Root node with label, yes, no branches'},
            'theme': {'type': 'string', 'default': 'minimal'}
        },
        'layout': {
            'direction': 'vertical',
            'h_spacing': 200,
            'v_spacing': 100,
            'start_x': 300,
            'start_y': 50
        },
        'box_defaults': {
            'width': 140,
            'height': 60
        }
    },
    'swimlane': {
        'name': 'Swimlane Diagram',
        'description': 'Cross-functional flowchart with horizontal lanes',
        'parameters': {
            'lanes': {'type': 'list', 'description': 'List of lane dicts with name and steps'},
            'theme': {'type': 'string', 'default': 'minimal'}
        },
        'layout': {
            'lane_height': 120,
            'lane_width': 600,
            'start_x': 50,
            'start_y': 50,
            'step_spacing': 140
        },
        'box_defaults': {
            'width': 100,
            'height': 50
        }
    },
    'gantt': {
        'name': 'Gantt Chart',
        'description': 'Project timeline with tasks and durations',
        'parameters': {
            'tasks': {'type': 'list', 'description': 'List of task dicts with name, start, duration'},
            'theme': {'type': 'string', 'default': 'tech'}
        },
        'layout': {
            'start_x': 150,
            'start_y': 50,
            'row_height': 40,
            'day_width': 30,
            'label_width': 120
        },
        'box_defaults': {
            'height': 30
        }
    },
    'ishikawa': {
        'name': 'Ishikawa (Fishbone) Diagram',
        'description': 'Root cause analysis diagram',
        'parameters': {
            'problem': {'type': 'string', 'description': 'The problem/effect'},
            'causes': {'type': 'list', 'description': 'List of cause dicts with category and items'},
            'theme': {'type': 'string', 'default': 'minimal'}
        },
        'layout': {
            'start_x': 50,
            'start_y': 200,
            'spine_length': 500,
            'bone_spacing': 100,
            'bone_length': 120
        },
        'box_defaults': {
            'width': 100,
            'height': 40
        }
    }
}


class TemplatesMixin:
    """Mixin providing template-based diagram generation."""

    def __init__(self):
        """Initialize template-related state."""
        super().__init__()
        self._templates_dir = None

    def set_templates_dir(self, path):
        """Set the directory for custom templates.

        Args:
            path: Directory path for template JSON files

        Returns:
            self for method chaining
        """
        self._templates_dir = path
        return self

    def list_templates(self):
        """List available templates.

        Returns:
            List of template names
        """
        templates = list(BUILTIN_TEMPLATES.keys())

        if self._templates_dir and os.path.exists(self._templates_dir):
            for f in os.listdir(self._templates_dir):
                if f.endswith('.json'):
                    templates.append(f[:-5])

        return sorted(set(templates))

    def get_template(self, name):
        """Get a template definition.

        Args:
            name: Template name

        Returns:
            Template dict
        """
        if name in BUILTIN_TEMPLATES:
            return BUILTIN_TEMPLATES[name].copy()

        if self._templates_dir:
            path = os.path.join(self._templates_dir, f"{name}.json")
            if os.path.exists(path):
                with open(path, 'r') as f:
                    return json.load(f)

        raise ValueError(f"Template '{name}' not found")

    def from_template(self, template_name, data):
        """Generate diagram from template with data substitution.

        Args:
            template_name: Name of built-in or custom template
            data: Dict with labels, parameters, etc.

        Returns:
            self for method chaining

        Example:
            editor.from_template('flowchart_vertical', {
                'steps': ['Input', 'Process', 'Output'],
                'theme': 'medical'
            })
        """
        template = self.get_template(template_name)

        # Create new diagram if needed
        if self.root is None:
            self.create()

        # Apply theme if specified
        theme = data.get('theme', template.get('parameters', {}).get('theme', {}).get('default'))
        if theme:
            self.load_theme(theme)

        # Route to specific template generator
        if template_name == 'flowchart_vertical':
            self._generate_flowchart_vertical(template, data)
        elif template_name == 'flowchart_horizontal':
            self._generate_flowchart_horizontal(template, data)
        elif template_name == 'timeline_horizontal':
            self._generate_timeline_horizontal(template, data)
        elif template_name == 'architecture_3tier':
            self._generate_architecture_3tier(template, data)
        elif template_name == 'decision_tree':
            self._generate_decision_tree(template, data)
        elif template_name == 'swimlane':
            self._generate_swimlane(template, data)
        elif template_name == 'gantt':
            self._generate_gantt(template, data)
        elif template_name == 'ishikawa':
            self._generate_ishikawa(template, data)
        else:
            # Generic template - use DRD-like structure if provided
            self._generate_generic(template, data)

        return self

    def _generate_flowchart_vertical(self, template, data):
        """Generate a vertical flowchart."""
        steps = data.get('steps', [])
        layout = template['layout']
        box_defaults = template['box_defaults']

        x = layout['start_x']
        y = layout['start_y']
        width = box_defaults['width']
        height = box_defaults['height']
        spacing = layout['spacing']

        prev_id = None
        for i, step in enumerate(steps):
            box_id = f"step_{i}"
            self.add_themed_box(box_id, x, y, width, height, step) if hasattr(self, 'add_themed_box') else self.add_box(box_id, x, y, width, height, step)

            if prev_id:
                arrow_id = f"arrow_{i-1}_{i}"
                self.add_themed_arrow(arrow_id, prev_id, box_id) if hasattr(self, 'add_themed_arrow') else self.add_arrow(arrow_id, prev_id, box_id)

            prev_id = box_id
            y += height + spacing

    def _generate_flowchart_horizontal(self, template, data):
        """Generate a horizontal flowchart."""
        steps = data.get('steps', [])
        layout = template['layout']
        box_defaults = template['box_defaults']

        x = layout['start_x']
        y = layout['start_y']
        width = box_defaults['width']
        height = box_defaults['height']
        spacing = layout['spacing']

        prev_id = None
        for i, step in enumerate(steps):
            box_id = f"step_{i}"
            self.add_themed_box(box_id, x, y, width, height, step) if hasattr(self, 'add_themed_box') else self.add_box(box_id, x, y, width, height, step)

            if prev_id:
                arrow_id = f"arrow_{i-1}_{i}"
                self.add_themed_arrow(arrow_id, prev_id, box_id) if hasattr(self, 'add_themed_arrow') else self.add_arrow(arrow_id, prev_id, box_id)

            prev_id = box_id
            x += width + spacing - width  # spacing includes box width

    def _generate_timeline_horizontal(self, template, data):
        """Generate a horizontal timeline with phases."""
        phases = data.get('phases', [])
        layout = template['layout']
        box_defaults = template['box_defaults']

        x = layout['start_x']
        y = layout['start_y']
        width = box_defaults['width']
        height = box_defaults['height']
        spacing = layout['spacing']

        prev_id = None
        for i, phase in enumerate(phases):
            # Phase can be a string or dict
            if isinstance(phase, str):
                label = phase
                sub_items = []
            else:
                label = phase.get('label', f'Phase {i+1}')
                sub_items = phase.get('sub_items', [])

            box_id = f"phase_{i}"

            # Adjust height if there are sub-items
            actual_height = height
            if sub_items:
                actual_height = max(height, 60 + len(sub_items) * 20)

            self.add_themed_box(box_id, x, y, width, actual_height, label) if hasattr(self, 'add_themed_box') else self.add_box(box_id, x, y, width, actual_height, label)

            # Add sub-items as smaller boxes inside
            for j, sub_item in enumerate(sub_items):
                sub_id = f"phase_{i}_sub_{j}"
                sub_y = y + 40 + j * 20
                sub_width = width - 10
                sub_height = 18
                self.add_box(sub_id, x + 5, sub_y, sub_width, sub_height, sub_item)

            if prev_id:
                arrow_id = f"arrow_{i-1}_{i}"
                self.add_themed_arrow(arrow_id, prev_id, box_id) if hasattr(self, 'add_themed_arrow') else self.add_arrow(arrow_id, prev_id, box_id)

            prev_id = box_id
            x += spacing

    def _generate_architecture_3tier(self, template, data):
        """Generate a 3-tier architecture diagram."""
        layers = data.get('layers', [
            {'label': 'Presentation Layer', 'components': []},
            {'label': 'Business Logic Layer', 'components': []},
            {'label': 'Data Layer', 'components': []}
        ])
        layout = template['layout']
        box_defaults = template['box_defaults']

        x = layout['start_x']
        y = layout['start_y']
        width = box_defaults['width']
        height = box_defaults['height']
        spacing = layout['spacing']

        prev_id = None
        for i, layer in enumerate(layers):
            label = layer.get('label', f'Layer {i+1}')
            components = layer.get('components', [])

            box_id = f"layer_{i}"
            self.add_themed_box(box_id, x, y, width, height, label) if hasattr(self, 'add_themed_box') else self.add_box(box_id, x, y, width, height, label)

            # Add components as smaller boxes below the layer
            comp_width = width // max(len(components), 1) - 10
            comp_x = x
            for j, comp in enumerate(components):
                comp_id = f"layer_{i}_comp_{j}"
                self.add_box(comp_id, comp_x + 5, y + 30, comp_width, 40, comp)
                comp_x += comp_width + 10

            if prev_id:
                arrow_id = f"arrow_{i-1}_{i}"
                self.add_themed_arrow(arrow_id, prev_id, box_id, dashed=True) if hasattr(self, 'add_themed_arrow') else self.add_dashed_arrow(arrow_id, prev_id, box_id)

            prev_id = box_id
            y += spacing

    def _generate_decision_tree(self, template, data):
        """Generate a decision tree."""
        root = data.get('root', {'label': 'Decision?', 'yes': 'Yes path', 'no': 'No path'})
        layout = template['layout']
        box_defaults = template['box_defaults']

        self._build_decision_node(root, layout['start_x'], layout['start_y'],
                                  layout['h_spacing'], layout['v_spacing'],
                                  box_defaults, 0)

    def _build_decision_node(self, node, x, y, h_spacing, v_spacing, box_defaults, depth, parent_id=None, branch=None):
        """Recursively build decision tree nodes."""
        if isinstance(node, str):
            # Leaf node
            node_id = f"node_{depth}_{x}"
            self.add_themed_box(node_id, x, y, box_defaults['width'], box_defaults['height'], node) if hasattr(self, 'add_themed_box') else self.add_box(node_id, x, y, box_defaults['width'], box_defaults['height'], node)
            if parent_id:
                arrow_id = f"arrow_{parent_id}_{node_id}"
                self.add_themed_arrow(arrow_id, parent_id, node_id, label=branch) if hasattr(self, 'add_themed_arrow') else self.add_arrow(arrow_id, parent_id, node_id, branch or '')
            return

        label = node.get('label', 'Decision?')
        node_id = f"node_{depth}_{x}"
        self.add_themed_box(node_id, x, y, box_defaults['width'], box_defaults['height'], label) if hasattr(self, 'add_themed_box') else self.add_box(node_id, x, y, box_defaults['width'], box_defaults['height'], label)

        if parent_id:
            arrow_id = f"arrow_{parent_id}_{node_id}"
            self.add_themed_arrow(arrow_id, parent_id, node_id, label=branch) if hasattr(self, 'add_themed_arrow') else self.add_arrow(arrow_id, parent_id, node_id, branch or '')

        # Build yes and no branches
        h_offset = h_spacing // (2 ** (depth + 1))
        next_y = y + v_spacing

        if 'yes' in node:
            self._build_decision_node(node['yes'], x - h_offset, next_y, h_spacing, v_spacing, box_defaults, depth + 1, node_id, 'YES')

        if 'no' in node:
            self._build_decision_node(node['no'], x + h_offset, next_y, h_spacing, v_spacing, box_defaults, depth + 1, node_id, 'NO')

    def _generate_generic(self, template, data):
        """Generate diagram from generic template definition."""
        # If template has boxes and arrows defined, use them
        if 'boxes' in data:
            for box in data['boxes']:
                self.add_box(
                    box.get('id'),
                    box.get('x', 0),
                    box.get('y', 0),
                    box.get('width', 100),
                    box.get('height', 60),
                    box.get('label', '')
                )

        if 'arrows' in data:
            for arrow in data['arrows']:
                if arrow.get('dashed'):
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

    def _generate_swimlane(self, template, data):
        """Generate a swimlane (cross-functional) diagram.

        Enhanced version supporting:
        - Semantic color variants per lane/step
        - Theme-aware styling
        - Flexible layout options

        Data format:
            lanes: List of lane dicts:
                - name: Lane label
                - color: Color variant (primary, secondary, warning, etc.)
                - steps: List of step dicts or strings:
                    - label: Step text
                    - color: Optional color variant override
        """
        lanes = data.get('lanes', [])
        layout = template['layout']
        box_defaults = template['box_defaults']

        lane_height = layout.get('lane_height', 120)
        lane_width = layout.get('lane_width', 600)
        start_x = layout.get('start_x', 50)
        start_y = layout.get('start_y', 50)
        step_spacing = layout.get('step_spacing', 140)
        label_width = layout.get('label_width', 100)
        step_width = box_defaults.get('width', 100)
        step_height = box_defaults.get('height', 50)

        # Title if provided
        title = data.get('title')
        if title:
            title_style = ("text;html=1;strokeColor=none;fillColor=none;align=left;"
                          "verticalAlign=middle;whiteSpace=wrap;rounded=0;fontSize=16;"
                          "fontStyle=1;fontFamily=Times New Roman;fontColor=#000000;")
            self.add_box('title', start_x, start_y - 40, 500, 30, f'<b>{title}</b>', title_style)

        # Get palette for theming
        palette_name = data.get('palette', 'medical')
        try:
            palette = self.get_palette(palette_name)
        except (ValueError, AttributeError):
            # Fallback palette
            palette = {
                'primary': '#B4C6E7', 'secondary': '#D9E5F5', 'success': '#C6EFCE',
                'warning': '#FFF2CC', 'danger': '#FFD9D9', 'muted': '#F5F5F5',
                'stroke': '#404040', 'text': '#000000'
            }

        # Default lane colors cycle
        default_colors = ['warning', 'secondary', 'primary', 'muted', 'muted']

        for i, lane in enumerate(lanes):
            # Parse lane data
            if isinstance(lane, str):
                lane_name = lane
                steps = []
                lane_color = default_colors[i % len(default_colors)]
            else:
                lane_name = lane.get('name', f'Lane {i+1}')
                steps = lane.get('steps', [])
                lane_color = lane.get('color', default_colors[i % len(default_colors)])

            lane_y = start_y + i * lane_height

            # Draw lane background
            bg_id = f"lane_{i}_bg"
            bg_style = (f"rounded=0;whiteSpace=wrap;html=1;fillColor={palette.get('muted', '#F5F5F5')};"
                       f"strokeColor=#CCCCCC;strokeWidth=1;")
            self.add_box(bg_id, start_x, lane_y, lane_width, lane_height, '', bg_style)

            # Draw lane label
            label_id = f"lane_{i}_label"
            label_fill = palette.get(lane_color, palette.get('primary', '#E0E0E0'))
            label_style = (f"rounded=0;whiteSpace=wrap;html=1;fillColor={label_fill};"
                          f"strokeColor={palette.get('stroke', '#404040')};strokeWidth=1.5;"
                          f"fontFamily=Times New Roman;fontColor={palette.get('text', '#000000')};"
                          f"fontSize=10;fontStyle=1;verticalAlign=middle;align=center;")
            self.add_box(label_id, start_x, lane_y, label_width, lane_height, f'<b>{lane_name}</b>', label_style)

            # Draw steps in lane
            prev_step_id = None
            content_start_x = start_x + label_width + 10

            for j, step in enumerate(steps):
                # Parse step data
                if isinstance(step, str):
                    step_label = step
                    step_color = None
                else:
                    step_label = step.get('label', str(step))
                    step_color = step.get('color')

                step_id = f"lane_{i}_step_{j}"
                step_x = content_start_x + j * step_spacing
                step_y_centered = lane_y + (lane_height - step_height) / 2

                # Determine step fill color
                if step_color:
                    fill_color = palette.get(step_color, step_color)
                else:
                    fill_color = '#FFFFFF'

                step_style = (f"rounded=0;whiteSpace=wrap;html=1;fillColor={fill_color};"
                             f"strokeColor={palette.get('stroke', '#404040')};strokeWidth=1.5;"
                             f"fontFamily=Times New Roman;fontColor={palette.get('text', '#000000')};fontSize=9;")

                self.add_box(step_id, step_x, step_y_centered, step_width, step_height, step_label, step_style)

                # Connect to previous step with arrow
                if prev_step_id:
                    arrow_id = f"arrow_{i}_{j-1}_{j}"
                    arrow_style = (f"edgeStyle=none;rounded=0;html=1;endArrow=classic;endFill=1;"
                                  f"strokeWidth=2;strokeColor={palette.get('stroke', '#404040')};")
                    self.add_arrow(arrow_id, prev_step_id, step_id, '', arrow_style)

                prev_step_id = step_id

        # Add legend if requested
        if data.get('show_legend', False):
            legend_y = start_y + len(lanes) * lane_height + 20
            legend_items = data.get('legend', [
                ('success', 'Routine'), ('warning', 'Expedited'), ('danger', 'Critical')
            ])

            legend_x = start_x
            self.add_box('legend_title', legend_x, legend_y, 60, 20,
                        '<b>Legend:</b>',
                        "text;html=1;strokeColor=none;fillColor=none;align=left;fontSize=9;fontStyle=1;")

            for k, (color_var, label) in enumerate(legend_items):
                item_x = legend_x + 70 + k * 90
                item_id = f"legend_{k}"
                fill = palette.get(color_var, '#FFFFFF')
                item_style = (f"rounded=0;whiteSpace=wrap;html=1;fillColor={fill};"
                             f"strokeColor={palette.get('stroke', '#404040')};strokeWidth=1.5;"
                             f"fontFamily=Times New Roman;fontSize=8;")
                self.add_box(item_id, item_x, legend_y, 80, 20, label, item_style)

    def _generate_gantt(self, template, data):
        """Generate a Gantt chart."""
        tasks = data.get('tasks', [])
        layout = template['layout']
        box_defaults = template['box_defaults']

        start_x = layout['start_x']
        start_y = layout['start_y']
        row_height = layout['row_height']
        day_width = layout['day_width']
        label_width = layout['label_width']
        bar_height = box_defaults['height']

        # Find max duration for header
        max_end = 0
        for task in tasks:
            end = task.get('start', 0) + task.get('duration', 1)
            max_end = max(max_end, end)

        # Draw header row with day numbers
        for d in range(max_end + 1):
            header_id = f"header_{d}"
            self.add_box(header_id, start_x + d * day_width, start_y - 30, day_width, 25, str(d))
            self.set_fill_color(header_id, '#E3F2FD')
            self.set_font(header_id, size=9)

        # Draw tasks
        colors = ['#4CAF50', '#2196F3', '#FF9800', '#9C27B0', '#F44336', '#00BCD4']
        for i, task in enumerate(tasks):
            name = task.get('name', f'Task {i+1}')
            task_start = task.get('start', 0)
            duration = task.get('duration', 1)

            task_y = start_y + i * row_height

            # Task label
            label_id = f"task_label_{i}"
            self.add_box(label_id, start_x - label_width - 10, task_y, label_width, bar_height, name)
            self.set_fill_color(label_id, '#FAFAFA')

            # Task bar
            bar_id = f"task_bar_{i}"
            bar_x = start_x + task_start * day_width
            bar_width = duration * day_width
            self.add_box(bar_id, bar_x, task_y, bar_width, bar_height, '')
            self.set_fill_color(bar_id, colors[i % len(colors)])
            self.set_rounded(bar_id, True, 5)

    def _generate_ishikawa(self, template, data):
        """Generate an Ishikawa (fishbone) diagram."""
        problem = data.get('problem', 'Problem')
        causes = data.get('causes', [])
        layout = template['layout']
        box_defaults = template['box_defaults']

        start_x = layout['start_x']
        start_y = layout['start_y']
        spine_length = layout['spine_length']
        bone_spacing = layout['bone_spacing']
        bone_length = layout['bone_length']

        # Draw the "head" (problem box)
        head_id = 'problem'
        head_x = start_x + spine_length
        self.add_box(head_id, head_x, start_y - 30, 120, 60, problem)
        self.set_fill_color(head_id, '#FFCDD2')
        self.set_stroke(head_id, '#C62828', 2)

        # Draw spine (main horizontal line) - using a thin box
        spine_id = 'spine'
        self.add_box(spine_id, start_x, start_y, spine_length, 4, '')
        self.set_fill_color(spine_id, '#404040')

        # Draw cause bones alternating top and bottom
        num_causes = len(causes)
        for i, cause in enumerate(causes):
            category = cause.get('category', f'Cause {i+1}')
            items = cause.get('items', [])

            # Position along spine
            bone_x = start_x + 50 + i * bone_spacing

            # Alternate top and bottom
            is_top = (i % 2 == 0)
            bone_y_end = start_y - bone_length if is_top else start_y + bone_length

            # Draw category box at end of bone
            cat_id = f"cause_{i}"
            cat_y = bone_y_end - 20 if is_top else bone_y_end
            self.add_box(cat_id, bone_x - 40, cat_y, 80, 40, category)
            self.set_fill_color(cat_id, '#BBDEFB')

            # Draw bone line (using arrow)
            bone_arrow_id = f"bone_{i}"
            # Create a small anchor on spine
            anchor_id = f"anchor_{i}"
            self.add_box(anchor_id, bone_x - 2, start_y - 2, 4, 4, '')
            self.set_fill_color(anchor_id, '#404040')
            self.set_stroke(anchor_id, '#404040')

            self.add_arrow(bone_arrow_id, anchor_id, cat_id)

            # Draw sub-causes as smaller lines
            for j, item in enumerate(items):
                item_id = f"cause_{i}_item_{j}"
                item_x = bone_x + 20 + j * 15
                item_y = cat_y - 25 if is_top else cat_y + 45
                self.add_box(item_id, item_x - 30, item_y, 60, 20, item)
                self.set_fill_color(item_id, '#E3F2FD')
                self.set_font(item_id, size=8)

    def save_as_template(self, name, description=""):
        """Save current diagram as a reusable template.

        Args:
            name: Template name
            description: Template description

        Returns:
            Path to saved template file
        """
        if self._templates_dir is None:
            raise ValueError("No templates directory set. Call set_templates_dir() first.")

        # Export current diagram as DRD
        drd = self.to_drd()

        template = {
            'name': name,
            'description': description,
            'parameters': {},
            'boxes': drd.get('boxes', []),
            'arrows': drd.get('arrows', [])
        }

        os.makedirs(self._templates_dir, exist_ok=True)
        path = os.path.join(self._templates_dir, f"{name}.json")

        with open(path, 'w') as f:
            json.dump(template, f, indent=2)

        return path
