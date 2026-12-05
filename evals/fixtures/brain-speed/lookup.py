def lookup_many(rows, keys):
    result = []
    for key in keys:
        match = None
        for row in rows:
            if row["key"] == key:
                match = row
                break
        result.append(match)
    return result
