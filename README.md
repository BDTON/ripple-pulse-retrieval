# Ripple Pulse Retrieval

Bio-Engineered Mechanics LLC (BEM) measured how quickly MITRE + PRISM found document IDs and how often a model answered a question correctly with evidence. We ran two separate tests.

* **Search speed.** Across 830 BrowseComp-Plus questions, 95% of searches finished within 39.13 ms for MITRE + PRISM and 71.12 ms for Pyserini BM25. Both found very few relevant documents in their first ten results. Both scored 0.0173 on Recall@10.
* **Answer quality.** We asked 16 energy questions twice per setup. MITRE + PRISM produced 12 correct, supported answers in 32 attempts. Tantivy BM25 produced 8 and Tantivy with exact queries produced 10. The typical answer took 2.67 ms longer with MITRE + PRISM than with Tantivy BM25.

## Check the figures

Download [the spreadsheet data](rpr-results.csv) and [the check](check_results.py) into one folder. Run `python3 check_results.py` there with Python 3.9 or later. The script uses only the standard library and works offline. Expect a 45.0% drop in p95 search time and 53.3% fewer input tokens in the separate answer comparison with Tantivy BM25.

The CSV contains five summary rows. Empty cells mark measures outside that test. The 24 evidence checks measure whether the system found the source material. The 32 answer checks measure what the model wrote. The script checks published numbers. Running the engines again requires a separate evaluation.

## Sources and independent testing

Read [the study](https://rprer.com/research/), [the test conditions](https://rprer.com/methodology/) and [the source measurements](https://pavona.locker/measured/). [BEM](https://bem.llc/technology/) ran these tests. We welcome independent reruns and corrections. Please include the dataset version, machine, settings, failures and results for each system. Contact founder@bem.llc to arrange access. Keep private records and credentials out of public issues.
