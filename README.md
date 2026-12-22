# ML Reliability Diagram Lab

Builds binary calibration bins and reports observed rates, ECE and Brier score.

This is an offline Python 3.11+ portfolio demo. Inputs used by the demo and tests are synthetic; no services, credentials or third-party Python packages are needed.

## Run the demo and tests

```sh
python lab.py
python -m unittest -v
```

## Example

The demo calls:

```python
reliability([(0.05, 0), (0.35, 1), (0.49, 0), (0.8, 1), (1.0, 0)], bins=4)
```

Output:

```json
{
  "bins": [
    {
      "lower": 0.0,
      "upper": 0.25,
      "count": 1,
      "mean_probability": 0.05,
      "observed_rate": 0.0
    },
    {
      "lower": 0.25,
      "upper": 0.5,
      "count": 2,
      "mean_probability": 0.42,
      "observed_rate": 0.5
    },
    {
      "lower": 0.5,
      "upper": 0.75,
      "count": 0,
      "mean_probability": null,
      "observed_rate": null
    },
    {
      "lower": 0.75,
      "upper": 1.0,
      "count": 2,
      "mean_probability": 0.9,
      "observed_rate": 0.5
    }
  ],
  "ece": 0.202,
  "brier": 0.34102
}
```

## Scope and limitations

Uniform-width bins use left-closed intervals, including 1 in the last bin. ECE depends on binning; empty bins report null means and no uncertainty interval is estimated.
