# CSV recipes

Small Python utilities for people working with catalog exports, spreadsheets and supplier lists. The example runs locally using only the Python standard library. It reads a CSV string and returns dictionaries. Quoted fields, leading zeros and the original order are preserved.

## Try the free recipe

```python
from recipe import solve

rows = solve("SKU,UnitPrice\n 001 ,4.25\n001,4.25\n")
assert rows == [{"item_id": "001", "price": "4.25"}]
```

Run `python3 -m unittest` from this directory to check the sample. The code trims fields and keeps the first copy of each distinct mapped row. It raises a ValueError for missing or duplicate headers and inconsistent row lengths.

## Request a custom version

NewkingmanTech offers an optional **$19 USD custom CSV function**. The free example above is available without placing an order. A custom request covers one header mapping, optional whitespace trimming and optional removal of duplicate output rows. You receive a self-contained Python function in your public issue. No installation, private data handling, application integration or ongoing service is included.

1. [Open the mapping form](https://github.com/Ghost-NKT/csv-recipes/issues/new?template=mapping.md). Leave the title and consent line unchanged. Replace the sample mapping and example with your own synthetic values.
2. Give each input column a unique output name. Use 1–12 names starting with a letter and containing only letters, digits and underscores, up to 32 characters each. Use JSON booleans for `trim` and `unique`. Include 1–5 short examples with nonempty expected output. Keep the request under 3,200 characters.
3. Submit only if you agree to automated public delivery and payment through Square. An automated worker checks the examples and additional test cases. Unsupported or failing requests receive no automatic delivery. Close the issue to withdraw a pending request.
4. Check the reply from **Ghost-NKT**. Review the code before use. Pay once through the Square link in that reply if the solution meets your request. Applicable tax is displayed at checkout. No payment is taken automatically.

Everything in an issue is public. Never post actual customer records, confidential column names, credentials or payment information. For help, reply to your issue without including private details.
