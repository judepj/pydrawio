"""3-Tier Architecture Diagram

Demonstrates the architecture_3tier template with the tech theme.
Creates a layered architecture diagram with Presentation, Business Logic,
and Data tiers — each containing multiple components.
"""

from pydrawio import DiagramEditor

editor = DiagramEditor()

editor.from_template('architecture_3tier', {
    'layers': [
        {'label': 'Presentation', 'components': ['React App', 'Mobile App', 'Admin Dashboard']},
        {'label': 'Business Logic', 'components': ['API Gateway', 'Auth Service', 'Data Pipeline']},
        {'label': 'Data', 'components': ['PostgreSQL', 'Redis Cache', 'S3 Storage']},
    ],
    'theme': 'tech'
})

editor.save('examples/output/architecture_3tier.drawio')
print("Saved: examples/output/architecture_3tier.drawio")
