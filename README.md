# Prior Authorisation Workflow Blueprint

**Course:** Prompt Engineering, AI & ML for Healthcare Managers | MBA Healthcare Management  
**Purpose:** Demonstrate an administrative completeness gate before a human reviews a prior-authorisation submission.

## Run
```bash
python -m unittest -v
python demo.py
```

The prototype checks whether a synthetic case contains five required fields: patient reference, payer, procedure, clinical documentation and estimate. Incomplete cases are routed for follow-up; complete cases are marked ready for human review.

## Critical boundaries
“Ready for human review” does not mean medically necessary, payer-approved, eligible, submitted or authorised. The prototype does not interpret clinical records, determine coverage, access payer systems or make clinical decisions.

## Academic extension
Add a configurable payer/document checklist, field-level validation, audit trail, missing-document reason codes, turnaround-time measures and test cases for malformed or contradictory data. Use fictional records only.
