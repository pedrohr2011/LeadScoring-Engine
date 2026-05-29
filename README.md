# LeadScoring Engine

LeadScoring Engine is an explainable API-ready scoring core for CRM lead prioritization.

## Problem

Sales teams often receive leads from many channels but lack a clear way to decide who should be contacted first. This project turns business criteria into transparent scoring rules and recommended CRM actions.

## Demo Flow

```bash
python -m lead_scoring.cli examples/leads.csv
```

Example output:

```text
ana@example.com,100,hot,call_now
```

## Architecture

- `models.py` validates lead inputs and score outputs.
- `scoring.py` contains explainable business rules.
- `batch.py` scores CSV files for operational workflows.
- `cli.py` exposes the batch flow.

## Tech Stack

Python 3.14, standard library, unittest, CSV fixtures, and a structure ready for FastAPI or CRM webhook integration.

## Local Setup

```bash
cd LeadScoring-Engine
python -m unittest discover -s tests -v
```

## What This Demonstrates

- Business-rule translation into code
- Explainable scoring for sales operations
- Input validation
- Batch data processing
- Automation thinking for CRM workflows

## Roadmap

- Add FastAPI endpoints.
- Add CRM webhook simulation.
- Add configurable scoring weights.
- Add historical score reports.

See also: [Portuguese README](README.pt-BR.md).
