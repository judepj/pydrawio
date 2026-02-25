"""Product Launch Timeline

Demonstrates the timeline_horizontal template with the minimal theme.
Creates a timeline showing phases of a product launch, each with sub-items.
"""

from pydrawio import DiagramEditor

editor = DiagramEditor()

editor.from_template('timeline_horizontal', {
    'phases': [
        {'label': 'Research', 'sub_items': ['Market Analysis', 'User Interviews', 'Competitor Audit']},
        {'label': 'Design', 'sub_items': ['Wireframes', 'Prototypes', 'User Testing']},
        {'label': 'Development', 'sub_items': ['MVP Build', 'QA Testing']},
        {'label': 'Beta', 'sub_items': ['Private Beta', 'Feedback Collection']},
        {'label': 'Launch', 'sub_items': ['Marketing Push', 'GA Release']},
    ],
    'theme': 'minimal'
})

editor.save('examples/output/product_launch_timeline.drawio')
print("Saved: examples/output/product_launch_timeline.drawio")
