# concentration-risk-audit

Quantify long-only portfolio concentration by asset and disclosed groups with explicit HHI scale.

This zero-dependency Python tool is designed for analysts, data engineers, and developers working with explicit, local finance data. It makes no network calls, does not place orders, and is not investment, legal or tax advice.

## Quick start

Python 3.10+; no package installation required.

```sh
git clone https://github.com/1samyak/concentration-risk-audit.git
cd concentration-risk-audit
python concentration_audit.py example.json
python -m unittest -v
```

Use `-` to read JSON from stdin. Successful output is JSON; malformed or unsupported input returns exit status 2 and a diagnostic to stderr. Decimal results are represented as strings to avoid float rounding.

## Input and output

```json
{
  "holdings": [
    {
      "asset": "A",
      "group": "technology",
      "value": "50"
    },
    {
      "asset": "B",
      "group": "financials",
      "value": "30"
    },
    {
      "asset": "C",
      "group": "technology",
      "value": "10"
    },
    {
      "asset": "cash",
      "group": "cash",
      "value": "10"
    }
  ],
  "top_n": 2,
  "alert_weight": ".30"
}
```

The included [example output](example-output.json) is generated from this synthetic fixture.

Values must be comparable and nonnegative, and the total positive. Include cash explicitly to compute concentration on total portfolio value. Assets must represent consolidated economic holdings; aggregate separate positions in the same asset first. HHI = sum of squared fractional weights, reported on both 0–1 and 0–10,000 scales; the effective number is 1/HHI. Top-N weights and strict user-defined weight threshold are reported. Group rows include explicit unknown classifications; group HHI is withheld if any positive unclassified weight remains. HHI here is an arithmetic measure, not a risk forecast or regulatory antitrust assessment; it cannot capture correlation, leverage or common factors.

## Reference

[US Department of Justice HHI description](https://www.justice.gov/atr/herfindahl-hirschman-index). This tool uses the mathematical definition on portfolio holdings, not DOJ merger thresholds.

## License

MIT. See [LICENSE](LICENSE).
