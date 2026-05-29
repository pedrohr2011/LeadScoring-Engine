# Architecture

LeadScoring Engine separates validation, scoring, and batch processing.

1. `Lead` validates the minimum data required for a CRM decision.
2. `score_lead` applies transparent rules and produces explanations.
3. `score_csv` runs the same scoring behavior over operational CSV exports.

## Boundaries

- Models validate data shape.
- Scoring owns business rules.
- Batch processing owns file ingestion.
- CLI owns presentation.

## Failure Handling

Invalid leads fail early with explicit messages. Scoring explanations make it clear why a lead was marked hot, warm, or cold.
