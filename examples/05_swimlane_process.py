"""Employee Onboarding Swimlane

Demonstrates the swimlane template with the tech theme.
Creates a swimlane diagram showing the onboarding process
across HR, IT, and the hiring manager.
"""

from pydrawio import DiagramEditor

editor = DiagramEditor()

editor.from_template('swimlane', {
    'lanes': [
        {
            'name': 'HR',
            'steps': ['Send offer letter', 'Collect documents', 'Schedule orientation']
        },
        {
            'name': 'IT',
            'steps': ['Provision laptop', 'Create accounts', 'Set up VPN']
        },
        {
            'name': 'Hiring Manager',
            'steps': ['Assign buddy', 'Plan first week', 'Set 30-day goals']
        },
    ],
    'theme': 'tech'
})

editor.save('examples/output/employee_onboarding_swimlane.drawio')
print("Saved: examples/output/employee_onboarding_swimlane.drawio")
