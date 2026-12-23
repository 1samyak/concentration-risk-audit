# Concentration Risk Audit

Check whether a portfolio's reported number of positions disguises concentration in a handful of assets or groups. The results include ranked weights, top-N concentration and a Herfindahl-Hirschman Index (HHI).

## Example

```sh
python concentration_audit.py example.json
```

Four [example positions](example.json) have weights 50%, 30%, 10%, 10%. With top_n = 2, the [result](example-output.json) is:

- Top-two weight: 80%.
- Asset HHI: 0.36, or 3,600 on the 10,000 scale.
- Effective asset count: about 2.78.
- With technology at 60%, financials at 30%, cash at 10%, group HHI is 0.46.

## Interpretation

Supply unique asset identifiers, nonnegative comparable market values, an optional group per asset, optional top_n (default 3), and a fractional alert_weight threshold (default 0.25). Positions strictly above the threshold are flagged. Aggregate duplicate economic holdings before analysis and include cash to calculate exposure on total portfolio value.

HHI is the sum of squared fractional weights; effective count is 1/HHI. Missing group labels are reported as an unclassified bucket. Full group HHI is withheld when that bucket holds positive weight rather than pretending missing records form one sector.

HHI does not capture covariance, derivatives, leverage, common factors or future loss probability. This application is an arithmetic portfolio-concentration measure, not an antitrust assessment or trading recommendation. [DOJ HHI definition](https://www.justice.gov/atr/herfindahl-hirschman-index) is a mathematical reference only; its merger thresholds are not used.

## Local workflow

Python 3.10+ with no additional packages. JSON is read from a file or - stdin; Decimal outputs are strings. Invalid input exits 2.

```sh
python -m unittest -v
```

Fixtures are synthetic. No network calls or order placement; not investment, legal or tax advice.

[MIT License](LICENSE).
