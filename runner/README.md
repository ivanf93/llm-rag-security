# Benchmark analysis scripts

These are my original scripts for summarizing repeated runs, calculating statistics, and plotting the results. They retain the paths used in the original experiment.

From the repository root, install the analysis dependencies:

```sh
python -m pip install -r runner/requirements.txt
```

With a reviewed per-run CSV at `results/repeated/combined-repeated-results.csv`, run:

```sh
python runner/summarize_repeated_results.py
python runner/statistical_analysis.py
python runner/generate_graphs.py
```

The [evidence directory](../docs/evidence/) contains original aggregate CSVs and charts. The analysis scripts expect the per-run input schema. The aggregate CSVs are outputs and cannot substitute for that input.
