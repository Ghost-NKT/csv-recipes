"""Map SKU and UnitPrice columns from a CSV string to a list of plain records."""
def solve(data):
    import csv, io
    columns = {"SKU": "item_id", "UnitPrice": "price"}
    rows = csv.DictReader(io.StringIO(data, newline=""), strict=True)
    if not rows.fieldnames or len(set(rows.fieldnames)) != len(rows.fieldnames) or set(columns).difference(rows.fieldnames):
        raise ValueError("Missing or duplicate column")
    out, seen = [], set()
    for row in rows:
        if None in row or None in row.values():
            raise ValueError("Unexpected field count")
        values = tuple(row[key].strip() for key in columns)
        if values not in seen:
            seen.add(values)
            out.append(dict(zip(columns.values(), values)))
    return out
