"""Keep the first row for each key value.

Useful when merging contact lists that may contain duplicates.
"""


def dedupe_by_key(rows, key):
    seen = set()
    result = []
    for row in rows:
        value = row.get(key)
        if value in seen:
            continue
        seen.add(value)
        result.append(row)
    return result
