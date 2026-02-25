# pydrawio

**Programmatic draw.io diagram generation — built for AI assistants.**

Tell your AI assistant what diagram you need. It writes the code. You get a `.drawio` file you can open, edit, and share.

## Built for AI Assistants

pydrawio is designed so AI coding assistants can generate professional diagrams from natural language descriptions.

**Example conversation:**

> **You:** Create a flowchart showing our CI/CD pipeline: commit → build → test → deploy to staging → smoke tests → deploy to production. Use a tech color scheme.

> **AI assistant:**
> ```python
> from pydrawio import DiagramEditor
>
> editor = DiagramEditor()
> editor.from_template('flowchart_vertical', {
>     'steps': ['Commit', 'Build', 'Test', 'Deploy to Staging', 'Smoke Tests', 'Deploy to Production'],
>     'theme': 'tech'
> })
> editor.save('ci_cd_pipeline.drawio')
> ```

> **Result:** A styled flowchart saved as `ci_cd_pipeline.drawio` — open it in draw.io to view, edit, or export.

## Example Output

<table>
<tr>
<td><img src="examples/images/swimlane.png" width="400"/><br/><em>Swimlane — Employee Onboarding</em></td>
<td><img src="examples/images/org_chart_large.png" width="400"/><br/><em>Organization Chart</em></td>
</tr>
<tr>
<td><img src="examples/images/architecture.png" width="400"/><br/><em>3-Tier Architecture</em></td>
<td><img src="examples/images/org_chart.png" width="400"/><br/><em>Org Chart (manual construction)</em></td>
</tr>
</table>

See [`examples/`](examples/) for the scripts that generated these.

## Quick Start

```python
from pydrawio import DiagramEditor

editor = DiagramEditor()
editor.quick_diagram(
    boxes=[
        {'id': 'a', 'x': 50,  'y': 80, 'label': 'Client'},
        {'id': 'b', 'x': 250, 'y': 80, 'label': 'Server'},
        {'id': 'c', 'x': 450, 'y': 80, 'label': 'Database'},
    ],
    arrows=[
        {'id': 'a1', 'source': 'a', 'target': 'b', 'label': 'Request'},
        {'id': 'a2', 'source': 'b', 'target': 'c', 'label': 'Query'},
    ],
)
editor.save('my_diagram.drawio')
```

## Installation

```bash
pip install pydrawio
```

With optional health/medical icon support:

```bash
pip install pydrawio[icons]
```

## Templates

pydrawio ships with 8 built-in templates you can use with `from_template()`:

| Template | Description |
|----------|-------------|
| `flowchart_vertical` | Top-to-bottom flowchart |
| `flowchart_horizontal` | Left-to-right flowchart |
| `timeline_horizontal` | Phases with sub-items |
| `decision_tree` | Yes/no branching tree |
| `swimlane` | Multi-lane process diagram |
| `architecture_3tier` | Three-tier architecture |
| `gantt` | Gantt chart layout |
| `ishikawa` | Fishbone / cause-and-effect |

## Themes

Apply consistent color schemes with `load_theme()`:

| Theme | Style |
|-------|-------|
| `medical` | Clinical blue tones |
| `tech` | Modern dark accents |
| `minimal` | Clean grayscale |

```python
editor = DiagramEditor()
editor.from_template('flowchart_vertical', {
    'steps': ['Step 1', 'Step 2', 'Step 3'],
    'theme': 'tech'  # or 'medical', 'minimal'
})
```

## Using with AI Assistants

pydrawio works with any AI coding assistant that can execute Python:

- **Claude Code** — describe your diagram in the chat, Claude writes pydrawio code
- **Cursor** — use the AI pane to generate diagrams from descriptions
- **GitHub Copilot** — inline completions for pydrawio API calls
- **Aider** — command-line AI pair programming with diagram generation

The API is intentionally simple and well-documented so AI assistants can use it effectively without extensive context.

## Examples

See the [`examples/`](examples/) directory for runnable scripts:

| Example | What it demonstrates |
|---------|---------------------|
| `01_software_flowchart.py` | Flowchart template + tech theme |
| `02_project_timeline.py` | Timeline template + minimal theme |
| `03_org_chart.py` | Manual box/arrow construction |
| `04_decision_tree.py` | Decision tree template |
| `05_swimlane_process.py` | Swimlane template |
| `06_quick_diagram.py` | Minimal `quick_diagram` API |
| `07_architecture.py` | 3-tier architecture template |
| `08_large_org_chart.py` | Manual construction with color gradient |

## API Overview

### Core

```python
from pydrawio import DiagramEditor

editor = DiagramEditor()
editor.create()                    # New blank diagram
editor.open('existing.drawio')     # Open existing file
editor.save('output.drawio')       # Save to file
editor.list_elements()             # List element IDs
editor.get_element('box1')         # Get element by ID
editor.print_summary()             # Print diagram summary
```

### Shapes and Arrows

```python
editor.add_box('id', x, y, width, height, 'Label')
editor.add_arrow('id', 'source_id', 'target_id', 'Label')
editor.add_dashed_arrow('id', 'source_id', 'target_id')
```

### Styling

```python
editor.set_fill_color('box1', '#B4C6E7')
editor.set_stroke('box1', '#000000', 2)
editor.load_theme('tech')
editor.apply_theme()
```

### Templates

```python
editor.list_templates()
editor.from_template('flowchart_vertical', {'steps': [...], 'theme': 'tech'})
```

### Health Icons (optional)

```python
from pydrawio import DiagramEditor, HealthIconsManager

editor.add_health_icon('icon1', 'syringe', x=100, y=100)
editor.add_health_icon_to_box('box1', 'hospital')
```

## Contributing

Contributions are welcome! Please open an issue or submit a pull request.

```bash
git clone https://github.com/jsavarirajan/pydrawio.git
cd pydrawio
pip install -e '.[dev]'
pytest tests/ -v
```

## License

MIT License. See [LICENSE](LICENSE) for details.
