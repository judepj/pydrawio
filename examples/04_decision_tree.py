"""Bug Triage Decision Tree

Demonstrates the decision_tree template with the minimal theme.
Creates a decision tree for triaging incoming bug reports.
"""

from pydrawio import DiagramEditor

editor = DiagramEditor()

editor.from_template('decision_tree', {
    'root': {
        'label': 'Is it reproducible?',
        'yes': {
            'label': 'Is it a regression?',
            'yes': 'P0 — Fix immediately',
            'no': {
                'label': 'Affects >10% users?',
                'yes': 'P1 — Fix this sprint',
                'no': 'P2 — Add to backlog'
            }
        },
        'no': {
            'label': 'Reported by >3 users?',
            'yes': 'P2 — Investigate further',
            'no': 'P3 — Monitor'
        }
    },
    'theme': 'minimal'
})

editor.save('examples/output/bug_triage_decision_tree.drawio')
print("Saved: examples/output/bug_triage_decision_tree.drawio")
