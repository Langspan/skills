def visible_tasks(tasks, view="all"):
    if view not in {"all", "active", "completed"}:
        raise ValueError("Unknown task view")
    if view == "active":
        tasks[:] = [task for task in tasks if not task["done"]]
    elif view == "completed":
        tasks[:] = [task for task in tasks if task["done"]]
    return list(tasks)
