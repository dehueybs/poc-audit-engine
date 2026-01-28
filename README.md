# Proof of Contribution (PoC) – Audit Engine (Prototype)

PoC is a lightweight audit engine for DAO workstreams. It converts submitted artefacts into structured evidence,
applies deterministic rules to classify contribution complexity (C1–C4), and recommends a fair payable range
with reason-coded flags.

## What this repo demonstrates
- Work Evidence Report generation (JSON)
- Rule-based scoring and complexity classification (C1–C4)
- Payout caps / gates and risk flags (missing components, padding indicators)
- Audit hash generation (for optional anchoring)

## Quickstart
```bash
pip install -r requirements.txt
python -m poc_engine.cli examples/mandate_example.json
