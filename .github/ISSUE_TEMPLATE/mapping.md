---
name: Custom CSV mapper
about: Request a public Python solution for $19 USD if it meets your example. Synthetic data only.
title: "CSV mapping request"
---

I request a public automated Python solution here and a $19 USD Square payment link. All examples are synthetic. I will pay if the delivered function meets this request.

```json
{
  "columns": {
    "SKU": "item_id",
    "Cost": "unit_cost"
  },
  "trim": true,
  "unique": true,
  "examples": [
    {
      "input": "SKU,Cost\n 001 ,4.25\n001,4.25\n",
      "expected": [
        {
          "item_id": "001",
          "unit_cost": "4.25"
        }
      ]
    }
  ]
}
```
