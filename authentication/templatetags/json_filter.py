from django import template
import json

register = template.Library()


@register.filter
def json_pretty(value):
    """
    Format a dictionary as pretty-printed JSON
    """
    if isinstance(value, dict):
        return json.dumps(value, indent=2, sort_keys=True)
    return str(value)

