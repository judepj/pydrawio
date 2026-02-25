"""CI/CD Pipeline Flowchart

Demonstrates the flowchart_vertical template with the tech theme.
Creates a diagram showing a typical CI/CD pipeline: commit, build,
test, deploy to staging, and deploy to production.
"""

from pydrawio import DiagramEditor

editor = DiagramEditor()

editor.from_template('flowchart_vertical', {
    'steps': [
        'Git Commit',
        'Build',
        'Unit Tests',
        'Integration Tests',
        'Deploy to Staging',
        'Smoke Tests',
        'Deploy to Production',
    ],
    'theme': 'tech'
})

editor.save('examples/output/ci_cd_pipeline.drawio')
print("Saved: examples/output/ci_cd_pipeline.drawio")
