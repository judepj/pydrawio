# pydrawio Examples

Each script creates a `.drawio` file in the `output/` directory.

## Examples

| # | Script | Feature | Description |
|---|--------|---------|-------------|
| 1 | `01_software_flowchart.py` | `flowchart_vertical` template, tech theme | CI/CD pipeline flowchart |
| 2 | `02_project_timeline.py` | `timeline_horizontal` template, minimal theme | Product launch timeline with phases |
| 3 | `03_org_chart.py` | Manual construction, layout helpers, themed boxes | Organization chart with 3 levels |
| 4 | `04_decision_tree.py` | `decision_tree` template, minimal theme | Bug triage decision tree |
| 5 | `05_swimlane_process.py` | `swimlane` template, tech theme | Employee onboarding across departments |
| 6 | `06_quick_diagram.py` | `quick_diagram` API | Minimal request-response flow in ~5 lines |

## Running

```bash
pip install pydrawio
python examples/01_software_flowchart.py
```

Output files are saved to `examples/output/` and can be opened with [draw.io](https://app.diagrams.net/).
