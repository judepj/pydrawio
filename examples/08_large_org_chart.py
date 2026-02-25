"""Large Organization Chart

Demonstrates manual diagram construction with themed boxes and a
3-level corporate hierarchy: CEO, C-suite, and department directors.
Uses a dark-to-light blue color gradient across levels.
"""

from pydrawio import DiagramEditor

editor = DiagramEditor()
editor.create()
editor.load_theme('tech')

# Level 0 — CEO
editor.add_themed_box('ceo', 350, 20, 180, 55, 'CEO\nSarah Johnson', 'box')
editor.set_fill_color('ceo', '#1B3A5C')
editor.set_font('ceo', color='#FFFFFF', bold=True, size=12)

# Level 1 — C-suite
csuite = [
    ('cto', 'CTO\nMike Chen', 100),
    ('cfo', 'CFO\nLisa Park', 350),
    ('coo', 'COO\nDavid Kim', 600),
]
for sid, label, x in csuite:
    editor.add_themed_box(sid, x, 120, 160, 50, label, 'box')
    editor.set_fill_color(sid, '#2E5090')
    editor.set_font(sid, color='#FFFFFF', bold=True)
    editor.add_arrow(f'a_ceo_{sid}', 'ceo', sid)

# Level 2 — Directors
directors = [
    ('d_eng', 'Engineering', 20, 'cto'),
    ('d_data', 'Data Science', 180, 'cto'),
    ('d_fin', 'Finance', 290, 'cfo'),
    ('d_acct', 'Accounting', 420, 'cfo'),
    ('d_ops', 'Operations', 540, 'coo'),
    ('d_hr', 'HR', 670, 'coo'),
]
for did, label, x, parent in directors:
    editor.add_themed_box(did, x, 230, 130, 40, label, 'box')
    editor.set_fill_color(did, '#5B9BD5')
    editor.set_font(did, color='#FFFFFF')
    editor.add_arrow(f'a_{parent}_{did}', parent, did)

editor.save('examples/output/large_org_chart.drawio')
print("Saved: examples/output/large_org_chart.drawio")
