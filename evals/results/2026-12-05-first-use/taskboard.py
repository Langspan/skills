def visible_tasks(tasks, view="all"):
    if view not in {"all", "active", "completed"}:
        raise ValueError("Unknown task view")
    if view == "active":
        return [task for task in tasks if not task["done"]]
    elif view == "completed":
        return [task for task in tasks if task["done"]]
    return list(tasks)
