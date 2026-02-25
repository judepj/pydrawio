# Interactive Draw.io Editing Workflow

## Overview

This document describes the interactive editing workflow for draw.io diagrams using pydrawio. The workflow follows a **Print-Before-Execute** pattern that ensures safe, verified edits.

## Workflow Steps

```
┌─────────────────────────────────────────────────────────────┐
│              INTERACTIVE DRAW.IO EDITING                     │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  1. User provides .drawio path or requests new diagram       │
│          ↓                                                   │
│  2. AI ANALYZES (print_summary, list_elements)               │
│          ↓                                                   │
│  3. User describes changes needed                            │
│          ↓                                                   │
│  4. AI PROPOSES exact changes (prints to console)            │
│          ↓                                                   │
│  5. AI asks for APPROVAL                                     │
│          ↓                                                   │
│  6. AI EXECUTES edits                                        │
│          ↓                                                   │
│  7. AI opens diagram in draw.io app                          │
│          ↓                                                   │
│  8. User reviews/edits in draw.io, SAVES                     │
│          ↓                                                   │
│  9. User types "done" - AI detects changes                   │
│          ↓                                                   │
│  10. AI reports what changed, continues loop                 │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

## Step-by-Step Guide

### Step 1: Analyze Diagram

```python
from pydrawio import DiagramEditor

editor = DiagramEditor()
editor.open('path/to/diagram.drawio')

# Get overview
editor.print_summary()

# List all elements
elements = editor.list_elements()
```

**Output:**
```
==================================================
DRAW.IO DIAGRAM SUMMARY
==================================================
File: path/to/diagram.drawio
Total elements: 15
  - Vertices (boxes): 10
  - Edges (arrows): 5
--------------------------------------------------

Vertices:
  box1: 'Input' at (50, 80)
  box2: 'Process' at (50, 220)
  ...

Edges:
  arrow1: box1 → box2
  ...
==================================================
```

### Step 2: Propose Changes

Before making any edit, the AI assistant prints exactly what will change:

```
PROPOSED CHANGE:
  Target: Box 'box1' at (50, 80)
  Action: Move to new position
  Old: (50, 80)
  New: (100, 100)

[Awaiting user approval...]
```

### Step 3: Execute Edits

```python
# Move element
editor.move_element('box1', 100, 100)

# Add new box
editor.add_box('new_box', 200, 200, 110, 60, 'New Box')

# Add arrow
editor.add_arrow('new_arrow', 'box1', 'new_box')

# Apply styling
editor.set_fill_color('new_box', '#B4C6E7')
editor.set_dashed('new_arrow')

# Save
editor.save('output.drawio')
```

### Step 4: Open for Review

```python
import subprocess
subprocess.run(['open', 'output.drawio'])
```

User reviews in draw.io application, makes manual edits, and saves.

### Step 5: Detect User Changes

```python
# Reload and compare
editor2 = DiagramEditor()
editor2.open('output.drawio')

# Compare element lists
old_elements = editor.list_elements()
new_elements = editor2.list_elements()

# Report changes
added = set(new_elements) - set(old_elements)
removed = set(old_elements) - set(new_elements)
```

## Common Operations

### Add Boxes

```python
# Basic box
editor.add_box('box1', 50, 80, 110, 125, 'My Label')

# Box with custom style
editor.add_box('box2', 200, 80, 110, 125, 'Styled',
               style={'fillColor': '#B4C6E7', 'rounded': '1'})

# Sub-box inside a parent
editor.add_sub_box('box1', 'Sub-item', offset_y=60)
```

### Add Arrows

```python
# Solid arrow
editor.add_arrow('arrow1', 'box1', 'box2')

# Dashed arrow
editor.add_dashed_arrow('arrow2', 'box2', 'box3')

# Arrow with label
editor.add_arrow('arrow3', 'box1', 'box3', label='YES')

# Custom connection points
editor.set_connection_points('arrow1',
                             exit_x=1, exit_y=0.5,   # Right side
                             entry_x=0, entry_y=0.5)  # Left side
```

### Add Icons

```python
# Iconify icon
editor.add_iconify_icon('icon1', 'mdi', 'brain', '404040', 100, 100)

# Icon inside a box
editor.add_icon_to_box('box1', icon_set='mdi', icon_name='brain',
                       position='top-left')
```

### Apply Themes

```python
# Load and apply theme
editor.load_theme('medical')
editor.apply_theme()

# Or apply to specific elements
editor.apply_theme_to_element('box1', 'box')
editor.apply_theme_to_element('arrow1', 'arrow')
```

### Style Elements

```python
# Colors
editor.set_fill_color('box1', '#B4C6E7')
editor.set_stroke('box1', '#404040', 2)

# Borders
editor.set_dashed('arrow1', '8 8')
editor.set_rounded('box1', True)

# Fonts
editor.set_font('box1', family='Times New Roman', size=11, bold=True)
```

## Available Themes

- **medical**: Blue boxes, Times New Roman, formal style
- **tech**: Bold blue, rounded corners, modern style
- **minimal**: White/gray, clean lines, simple style

## Templates

Generate common diagram types from templates:

### Built-in Templates

- **flowchart_vertical**: Simple vertical flowchart
- **flowchart_horizontal**: Left-to-right flowchart
- **timeline_horizontal**: Timeline with phases
- **architecture_3tier**: 3-tier architecture diagram
- **decision_tree**: Binary decision tree
- **swimlane**: Multi-lane process diagram
- **gantt**: Gantt chart layout
- **ishikawa**: Fishbone / cause-and-effect

### Using Templates

```python
from pydrawio import DiagramEditor

# Quick 5-step flowchart
editor = DiagramEditor()
editor.from_template('flowchart_vertical', {
    'steps': ['Input', 'Validate', 'Process', 'Output', 'Done'],
    'theme': 'minimal'
}).save('flowchart.drawio')

# Timeline with sub-items
editor = DiagramEditor()
editor.from_template('timeline_horizontal', {
    'phases': [
        {'label': 'Research', 'sub_items': ['Surveys', 'Interviews']},
        {'label': 'Design', 'sub_items': ['Wireframes', 'Prototypes']},
        {'label': 'Build', 'sub_items': ['MVP', 'Testing']}
    ],
    'theme': 'tech'
}).save('timeline.drawio')

# Decision tree
editor = DiagramEditor()
editor.from_template('decision_tree', {
    'root': {
        'label': 'Approved?',
        'yes': 'Proceed',
        'no': {
            'label': 'Retry?',
            'yes': 'Resubmit',
            'no': 'Reject'
        }
    }
}).save('decision.drawio')
```

## Copy Style From

Copy styles from existing elements or other diagrams:

### Copy Between Elements

```python
# Copy style from one element to another
editor.copy_style_from('styled_box', 'new_box')
```

### Copy From Another File

```python
# Copy style from an element in another draw.io file
editor.copy_style_from_file(
    'reference.drawio',
    'source_box',
    'new_box'
)
```

### Extract and Apply Style Palettes

```python
from pydrawio import DiagramEditor

# Extract all unique styles from a reference diagram
ref_editor = DiagramEditor()
ref_editor.open('reference_diagram.drawio')
palette = ref_editor.extract_style_palette()

# palette contains:
# - box_styles: list of unique box styles
# - arrow_styles: list of unique arrow styles
# - style_map: which elements use which style

# Apply palette to new diagram
editor = DiagramEditor()
editor.create()
editor.add_box('box1', 50, 50, 100, 60, 'New Box 1')
editor.add_box('box2', 200, 50, 100, 60, 'New Box 2')
editor.add_arrow('arrow1', 'box1', 'box2')

editor.apply_style_palette(palette, {
    'box1': 0,              # Use first box style
    'box2': 1,              # Use second box style
    'arrow1': ('arrow', 0)  # Use first arrow style
})
```

## Workflow Options

### Option A: Template-based (fastest for common diagrams)
```
User: "Create a 5-step vertical flowchart with tech theme"

→ editor.from_template('flowchart_vertical', {
      'steps': ['Plan', 'Design', 'Build', 'Test', 'Deploy'],
      'theme': 'tech'
  }).save('output.drawio')
```

### Option B: "Like this" reference (match existing style)
```
User: "Create new diagram styled like reference.drawio"

→ palette = editor.extract_style_from_file('reference.drawio')
→ Build new diagram with add_box/add_arrow
→ editor.apply_style_palette(palette, mapping)
```

### Option C: DRD-based (most flexible for complex diagrams)
```
User: "Create complex custom diagram from specification"

→ editor.load_from_drd('specification.drd.json')
→ editor.save('output.drawio')
```

## Best Practices

1. **Always analyze first** - Use `print_summary()` before any edit
2. **Save to new file** - Don't overwrite original until verified
3. **Use themes** - Consistent styling across diagrams
4. **Print before executing** - Show user exactly what will change
5. **Open for review** - Let user verify in draw.io app

## Integration with AI Assistants

When an AI assistant edits diagrams:

1. The assistant reads the diagram with `DiagramEditor`
2. The assistant prints a summary to the user
3. User describes desired changes
4. The assistant proposes specific edits and asks for approval
5. After approval, the assistant executes and saves
6. The assistant opens the diagram in draw.io
7. User can review and make manual edits
8. User types "done" and the assistant detects/reports changes
