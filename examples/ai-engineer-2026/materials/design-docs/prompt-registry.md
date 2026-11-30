# Design: shared prompt and evaluation registry (fictional)

- Author: Alex Rivera
- Reviewers: platform team, two product teams
- Status: Accepted 2026-07-14 by the platform team; implemented by the platform team in Q3

## Problem

Three teams keep prompts in application code. A prompt change ships without evaluation, and no team can reuse
another's prompts or test sets.

## Decision

A versioned registry for prompts and their evaluation sets, served by the platform team. Every prompt version
must pass its evaluation set in CI before it can be promoted.

## Results (added 2026-11-02)

- 3 teams store prompts in the registry (support assistant, search, catalogue enrichment).
- Prompt changes for the support assistant ship weekly instead of monthly since August.
