# Design: route simple intents to a smaller model (fictional)

- Author: Alex Rivera
- Status: Released 2026-09-08 behind a flag; 100% of traffic since 2026-09-22

## Decision

Classify intent first; order-status, store-hours and return-policy questions go to the small model, everything
else to the large model. Before each traffic step, the evaluation gate must show graded answer quality within
0.05 points (out of 5) of the large-model baseline.

## Results

- Evaluation gate: graded quality 4.31 → 4.29 out of 5 on 420 questions (within the agreed 0.05 tolerance).
- Billing, 4 weeks before vs 4 weeks after full rollout: cost per conversation down about 38% (estimate; traffic
  mix changed slightly over the period).
