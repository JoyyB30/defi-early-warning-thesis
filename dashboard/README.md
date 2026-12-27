# Early Warning for DeFi Exploits - dashboard

Level 1: replay of the stored test results (no key needed). Level 2: live check of any wallet with the FROZEN model.

    pip install -r requirements.txt
    # Live Monitoring only: set ETHERSCAN_KEY as an environment variable or in .streamlit/secrets.toml (never commit it)
    streamlit run app.py

Level 2 modes
- Any wallet: address + reference time (now, or any past date/time in UTC). Only history before that time is used.
- Replay an exploit case: pick a case and "N hours before". With "at the exploit" the live score must match the stored study score.

Frozen files (frozen/): autoencoder.pt (sha256 starts c04fe92a526fa31a), frozen_settings.json (d218f0cd08fa265b),
autoencoder_weights.npz (the same weights as numpy, so torch is not needed).
Validation: python validate_dashboard.py  (reproduces the stored test results; add --live 36 and a key for the live check).
The Etherscan key is read from secrets or the environment and is never written to any file or output.

The modules audit.py, extlive.py, extensions.py, monitor/ and newexp/, and the files data/ext_*.csv, data/hard_test.csv,
data/new_exploits.csv and data/new_period_users.csv belong to the further exploration after the thesis (see EXTENSIONS.md).
They are not used by the five thesis pages and are not part of the thesis results.
