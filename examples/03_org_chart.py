"""Organization Chart

Demonstrates manual diagram construction with boxes, arrows,
and layout helpers. Creates a simple org chart with a CEO,
three VPs, and their direct reports.
"""

from pydrawio import DiagramEditor

editor = DiagramEditor()
editor.create()
editor.load_theme('tech')

# Executive level
editor.add_box('ceo', 300, 20, 140, 50, 'CEO\nJane Smith')
editor.apply_theme_to_element('ceo', 'box')

# VP level
vps = [
    ('vp_eng', 80, 120, 'VP Engineering\nAlex Chen'),
    ('vp_prod', 300, 120, 'VP Product\nMaria Lopez'),
    ('vp_sales', 520, 120, 'VP Sales\nTom Wilson'),
]
for vid, x, y, label in vps:
    editor.add_box(vid, x, y, 140, 50, label)
    editor.apply_theme_to_element(vid, 'box_secondary')
    editor.add_arrow(f'a_{vid}', 'ceo', vid)

# Team leads
teams = [
    ('lead_fe', 20, 220, 'Frontend Lead', 'vp_eng'),
    ('lead_be', 140, 220, 'Backend Lead', 'vp_eng'),
    ('lead_pm', 260, 220, 'Product Manager', 'vp_prod'),
    ('lead_ux', 380, 220, 'UX Designer', 'vp_prod'),
    ('lead_ae', 500, 220, 'Account Exec', 'vp_sales'),
    ('lead_se', 620, 220, 'Sales Engineer', 'vp_sales'),
]
for tid, x, y, label, parent in teams:
    editor.add_box(tid, x, y, 110, 40, label)
    editor.apply_theme_to_element(tid, 'sub_box')
    editor.add_arrow(f'a_{tid}', parent, tid)

editor.save('examples/output/org_chart.drawio')
print("Saved: examples/output/org_chart.drawio")
