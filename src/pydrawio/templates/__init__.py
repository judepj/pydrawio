"""Built-in diagram templates for pydrawio."""

import json
import importlib.resources


def get_template_path(name):
    """Get the filesystem path to a template JSON file.

    Args:
        name: Template name without .json extension
              (e.g., 'clinical_trial_timeline', 'consort_flow')

    Returns:
        Path object pointing to the template file
    """
    ref = importlib.resources.files(__package__) / f"{name}.json"
    return ref


def load_template(name):
    """Load a template as a Python dict.

    Args:
        name: Template name without .json extension
              (e.g., 'clinical_trial_timeline', 'consort_flow')

    Returns:
        dict with template data
    """
    ref = importlib.resources.files(__package__) / f"{name}.json"
    data = ref.read_text(encoding="utf-8")
    return json.loads(data)
