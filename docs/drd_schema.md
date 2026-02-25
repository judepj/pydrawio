# DRD (Diagram Representation Document) Schema

## Overview

DRD is a JSON format for specifying draw.io diagrams. It allows you to:
- Describe what you want in a diagram
- Export existing diagrams as templates
- Recreate diagrams from specifications

## Schema

```json
{
  "version": "1.0",
  "type": "diagram",
  "metadata": {
    "title": "My Diagram",
    "description": "Description of the diagram",
    "theme": "medical"
  },
  "boxes": [
    {
      "id": "box1",
      "label": "Step 1",
      "x": 50,
      "y": 80,
      "width": 110,
      "height": 60,
      "style": {
        "fillColor": "#B4C6E7",
        "strokeColor": "#404040",
        "fontSize": "11",
        "fontFamily": "Times New Roman"
      },
      "icon": {
        "set": "mdi",
        "name": "brain",
        "position": "top-left"
      },
      "sub_boxes": [
        {"label": "Sub-item 1", "offset_y": 40},
        {"label": "Sub-item 2", "offset_y": 60}
      ]
    }
  ],
  "arrows": [
    {
      "id": "arrow1",
      "source": "box1",
      "target": "box2",
      "label": "YES",
      "style": {
        "dashed": false,
        "strokeColor": "#404040"
      },
      "connection": {
        "exitX": 1,
        "exitY": 0.5,
        "entryX": 0,
        "entryY": 0.5
      }
    }
  ]
}
```

## Usage

### Creating from DRD

```python
from pydrawio import DiagramEditor

editor = DiagramEditor()
editor.load_from_drd('my_diagram.drd.json')
editor.save('output.drawio')
```

### Exporting to DRD

```python
from pydrawio import DiagramEditor

editor = DiagramEditor()
editor.open('existing.drawio')
editor.export_drd('template.drd.json')
```

### Analyzing a Template

```python
from pydrawio import DiagramEditor

editor = DiagramEditor()
editor.open('template.drawio')
analysis = editor.analyze_template()

print(f"Layout: {analysis['layout']}")
print(f"Colors: {analysis['color_scheme']}")
print(f"Box styles: {analysis['box_styles']}")
```

## Example: Simple Flowchart DRD

```json
{
  "version": "1.0",
  "type": "flowchart",
  "metadata": {
    "title": "Simple Process",
    "theme": "minimal"
  },
  "boxes": [
    {"id": "start", "label": "Start", "x": 50, "y": 50, "width": 80, "height": 40},
    {"id": "process", "label": "Process", "x": 50, "y": 120, "width": 80, "height": 40},
    {"id": "end", "label": "End", "x": 50, "y": 190, "width": 80, "height": 40}
  ],
  "arrows": [
    {"id": "a1", "source": "start", "target": "process"},
    {"id": "a2", "source": "process", "target": "end"}
  ]
}
```

## Example: Requesting a Diagram

When asking an AI assistant to create a diagram, you can provide requirements like:

```
Create a flowchart with:
- 3 main phases: Input, Process, Output
- Each phase has 2 sub-steps
- Arrows connect phases left to right
- Use the 'tech' theme
- Include icons for each phase
```

The AI assistant will interpret this and either:
1. Create a DRD JSON first, then generate the diagram
2. Use pydrawio directly to build the diagram

The DRD serves as an intermediate representation that ensures consistency.
