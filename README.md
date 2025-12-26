# App Review Trend Analysis – Agentic AI Approach

## Problem Statement
Analyze Google Play Store reviews received daily for a popular app and generate a rolling 30-day trend report of issues, requests, and feedback.

## App Chosen
Swiggy (Google Play Store)

## Approach
- Reviews are fetched from Google Play Store
- Reviews are treated as daily batches
- Each review is classified into an issue/topic
- Topic frequencies are tracked per day
- A rolling T-30 to T trend table is generated

## Current Implementation
- Rule-based topic extraction (baseline)
- Daily batch processing
- Trend report generation in tabular format

## Output
The output is a CSV file where:
- Rows represent topics
- Columns represent dates
- Cells contain frequency of topic occurrence


