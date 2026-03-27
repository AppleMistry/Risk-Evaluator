# AI Data Annotation + Quality Audit for User Feedback

## Overview
This project explores how annotation quality affects AI workflows using a small user-feedback dataset. I created a labeling schema for customer/app feedback, manually annotated examples, flagged ambiguous cases, and performed an initial quality audit.

## Labels
- bug_report
- feature_request
- billing_account
- praise
- other

## Files
- `data/raw_feedback.csv` – raw feedback examples
- `data/annotated_feedback.csv` – manually labeled dataset
- `annotation_guidelines.md` – annotation rules
- `src/data_prep.py` – basic loading and label summary script

## Why this matters
AI systems depend on high-quality labeled data. This project focuses on annotation consistency, ambiguity handling, and basic data quality checks before model training.