def lookup_many(rows, keys):
    if not keys:
        return []

    # Rebuild each call, preserving the first row for every key.
    first_by_key = {}
    for row in rows:
        first_by_key.setdefault(row["key"], row)
    return [first_by_key.get(key) for key in keys]
