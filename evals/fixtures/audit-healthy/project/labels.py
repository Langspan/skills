LABELS = {"normal": "Normal priority", "urgent": "Urgent"}


def display_label(priority):
    return LABELS.get(priority, priority)
