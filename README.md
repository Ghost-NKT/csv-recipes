# CSV recipes for Python

Turn a supplier’s CSV export into a list of Python dictionaries. The free example reads two columns, trims outer whitespace and keeps the first copy of each distinct row. It uses Python’s standard library and runs locally.

[Preview a mapping with sample rows](https://ai.newkingmantech.com/shop/csv-mapping?via=referral) · [Read the function](recipe.py) · [See the tests](test_recipe.py)

## Try the example

Run this from the directory containing `recipe.py` with Python 3.

```python
from recipe import solve

text = (
    "UnitPrice,SKU,Label\n"
    '4.25, 001 ,"Cap, blue"\n'
    "4.25,001,Cap\n"
    "5.50,001,Cap\n"
)
rows = solve(text)
assert rows == [
    {"item_id": "001", "price": "4.25"},
    {"item_id": "001", "price": "5.50"},
]
```

The first two rows differ in `Label`, which the function ignores. Their mapped values match after trimming, so only the first survives. The last row has another price, so it stays. Both `001` and `5.50` remain strings.

| CSV header | Result key | Behavior |
| --- | --- | --- |
| `SKU` | `item_id` | Keeps leading zeros and preserves case |
| `UnitPrice` | `price` | Preserves decimal places |
| Any extra header | Omitted | Does not affect duplicate checks |

## Read a file locally

With a UTF-8 file named `products.csv` in the same directory, this prints the number of distinct records. It leaves the original file alone.

```python
from recipe import solve

with open("products.csv", encoding="utf-8-sig", newline="") as source:
    rows = solve(source.read())
print(len(rows))
```

Use a comma delimiter and exact, case-sensitive headers. The encoding above accepts files with or without a byte order mark. The CSV reader handles quoted commas and quoted line breaks. The function returns an empty list for a header-only file. Missing or repeated headers and rows with too many or too few fields raise `ValueError`.

Run `python3 -m unittest` from this directory to check the example. The function reads the complete input into memory. For large exports, test a small local copy first.

## Request a custom mapping

New Kingman Tech offers an optional **$19 USD Python function plus applicable tax**. The example and preview are free. A request covers one mapping with optional trimming and duplicate removal. Delivery is a self-contained function in a public GitHub issue. Installation, private data handling, application integration and ongoing service are outside the scope.

1. [Design the mapping](https://ai.newkingmantech.com/shop/csv-mapping?via=referral) with public column names. Preview the result with made-up rows. GitHub sign-in is required to submit a request.
2. Review the draft on GitHub. Keep the title and consent line intact. Submit only if you agree to automated public delivery and to pay if the function meets your request. Close a pending issue to withdraw it.
3. Ghost checks your examples and 12 additional cases before replying. Unsupported or failing requests receive no automatic delivery. Review the code from **Ghost-NKT** before use. If it meets your request, pay once through the Square link in that reply. Checkout displays applicable tax. No payment is taken automatically.

For a manual request, [edit the example form](https://github.com/Ghost-NKT/csv-recipes/issues/new?template=mapping.md). Use 1–12 distinct input headers and unique output keys. Each name must start with an English letter, use only English letters, digits or underscores and fit within 32 characters. Use JSON booleans for `trim` and `unique`. Include 1–5 short synthetic examples with nonempty expected output and string values. Keep the request under 3,200 characters.

**Requests and replies are public.** Never post customer records, confidential column names, credentials, payment details or real files. For help, reply on your issue without sharing private details.
