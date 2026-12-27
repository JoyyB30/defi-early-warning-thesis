# Early Warning for DeFi Exploits

Implementation of the bachelor thesis *Early Warning for DeFi Exploits: Detecting Anomalous On-Chain Wallet Behavior Before Attacks Using Semi-Supervised Anomaly Detection, Label-Validated* (Joy Bassem Abadir, German International University and Ulm University).

An autoencoder is trained on normal Ethereum wallets only. It scores each wallet in the 24 hours before a prediction time from six behavioural features, and an alert threshold chosen on calibration data turns the score into a warning. On 36 unseen exploits (2023 to September 2026), the frozen model warned before 19 (52.8%), with 0.75% false warnings on 2,000 normal test wallets, an AUC of 0.81 and a median lead time of 24 hours.

**Thesis version:** the state of this repository used for the submitted thesis is tagged **`v1.0-thesis`**.

## Contents

| Folder or file | Purpose |
|---|---|
| `notebooks/` | The four Google Colab notebooks, numbered in the order in which they are run |
| `data/exploit_dataset_v1.3.csv` | The 48 verified exploit cases (the only input prepared by hand) |
| `results/` | Result tables of the **final six-feature analysis** |
| `dashboard/` | The Streamlit dashboard: `app.py`, `engine.py`, `validate_dashboard.py`, stored results (`data/`), frozen model (`frozen/`), requirements and container files |
| `requirements-notebooks.txt` | Packages used by the notebooks outside Colab |
| `app.py`, `requirements.txt` | Entry point and dependencies of the hosted copy on Streamlit Community Cloud; they only start `dashboard/app.py` |
| `.gitignore` | Excludes temporary files, local environments, secrets files and downloaded wallet histories |

### Notebooks

| Notebook | Purpose | Status |
|---|---|---|
| `01_implementation_eight_features_v1.9.ipynb` | Earlier analysis with the eight planned features | Earlier version, kept for the comparison in Section 4.4 |
| `02_implementation_six_features_v1.10.ipynb` | Analysis with six features (`DROP_PROTOCOL = True`) | **Final: produces all reported results** |
| `03_export_dashboard_results.ipynb` | Packs the final run into `dashboard_results.zip` for the dashboard | Run after 02 |
| `04_dashboard_colab.ipynb` | Starts the dashboard in Colab and validates it | Optional |

### Results (`results/`)

All files come from the final six-feature run (`variant: 6features` in `TEST_DONE.json`):
`test_results.csv` (main results of both threshold rules), `test_per_case.csv` (each of the 36 test exploits), `test_sensitivity.csv` (robustness subsets), `summary_test_results.csv` and `summary_design.csv` (summary tables), `window_choice.csv` (choice of the observation window), `ablation_calibration.csv` (feature-group ablation), `threshold_table_autoencoder.csv` (thresholds per budget) and `TEST_DONE.json` (guard file of the single test).

## Prerequisites

- A Google account for Google Colab (Python 3 runtime; no GPU needed).
- A free Etherscan API key, stored as the Colab secret `ETHERSCAN_KEY`.
- For the dashboard in Colab only: an ngrok token, stored as the Colab secret `NGROK_TOKEN`.

No keys or tokens are stored in this repository. Never commit them; keep them in Colab Secrets, Streamlit Secrets or environment variables.

## How to reproduce

1. **Preparation.** Store the Etherscan key as a Colab secret and upload `data/exploit_dataset_v1.3.csv` to the Colab session. Connecting Google Drive is optional and keeps a safety copy of the progress.
2. **Earlier analysis (optional).** Run `01_implementation_eight_features_v1.9.ipynb` from top to bottom. It is needed only to repeat the eight-feature comparison.
3. **Final analysis.** Run `02_implementation_six_features_v1.10.ipynb` from top to bottom. It downloads the wallet histories (or reuses those of step 2), trains, calibrates, freezes and tests the six-feature model once. Its outputs go to folders ending in `6features`.
4. **Export.** Run `03_export_dashboard_results.ipynb`. It reads the finished run and writes `dashboard_results.zip`.
5. **Dashboard.** Run `04_dashboard_colab.ipynb` (cell 1 starts the dashboard and prints a link; cell 2 runs the validation), or start it locally:

```bash
cd dashboard
pip install -r requirements.txt
streamlit run app.py
python validate_dashboard.py            # add --live 36 and an Etherscan key for the live check
```

Progress is saved continuously, so a stopped notebook continues where it stopped. The test step of each analysis is protected by a guard file and does not run a second time unless forced.

The hosted dashboard: https://defi-early-warningg-7psjceqnkk57xifr282rna.streamlit.app/

## Data

All data are public. The exploit table lists, for each case, its identifier, protocol, date, split, label tier, attack transaction, block, attacker wallet and the evidence for its inclusion. Wallet histories are not stored here; the notebooks read them from Ethereum mainnet through the Etherscan API. Normal wallets are drawn with fixed rules and a fixed random seed. The final results and the frozen model are included, so the reported results and the dashboard can be checked without repeating the downloads.

## Version information

- Final results: `02_implementation_six_features_v1.10.ipynb`.
- Frozen model: `dashboard/frozen/autoencoder.pt`, SHA-256 beginning `c04fe92a526fa31a` (shown on the Model and Limits page of the dashboard).
- `validate_dashboard.py` confirms that the dashboard reproduces 19/36, 0.75%, AUC 0.81 and the 24-hour lead time.

## Further exploration (not part of the thesis results)

The dashboard folder also contains work added after the thesis: checks of the false-warning rate, a real-time block scanner with Telegram alerts, and a test on exploits after the study period. These files are listed in `dashboard/README.md` and described in `dashboard/EXTENSIONS.md`. They are not used by the five thesis pages of the dashboard and do not change any thesis result.
