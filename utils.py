import json

def pretty_print_stage(title: str, content):
    """Prints formatted stage outputs for debugging."""
    print(f"\n=== {title} ===")
    if isinstance(content, (dict, list)):
        print(json.dumps(content, indent=2))
    else:
        print(content)
