"""Quick Diagram — Minimal Example

Demonstrates the quick_diagram API for creating simple diagrams
in just a few lines. Creates a basic request-response flow.
"""

from pydrawio import DiagramEditor

editor = DiagramEditor()
editor.quick_diagram(
    boxes=[
        {'id': 'client', 'x': 50,  'y': 80, 'label': 'Client'},
        {'id': 'api',    'x': 250, 'y': 80, 'label': 'API Gateway'},
        {'id': 'db',     'x': 450, 'y': 80, 'label': 'Database'},
    ],
    arrows=[
        {'id': 'a1', 'source': 'client', 'target': 'api',    'label': 'Request'},
        {'id': 'a2', 'source': 'api',    'target': 'db',     'label': 'Query'},
        {'id': 'a3', 'source': 'db',     'target': 'api',    'label': 'Result', 'dashed': True},
        {'id': 'a4', 'source': 'api',    'target': 'client', 'label': 'Response', 'dashed': True},
    ],
)
editor.save('examples/output/quick_diagram.drawio')
print("Saved: examples/output/quick_diagram.drawio")
