# AI Fraud Detection - Practice Project

> Academic / practice project for learning machine-learning anomaly detection. Not a production fraud system and not used on real transactions.

## Overview
A small Python project that scores transaction-like records for fraud risk, starting with transparent rules and building towards an Isolation Forest model. Related to my FinShield work, but kept as a separate learning sandbox.

## Problem
Fraud is rare and patterns change, so simple thresholds miss cases and create false alarms. This project explores how anomaly detection can flag unusual amount, timing and velocity for review.

## Features
- Rule-based risk score (amount, hour, transaction velocity)
- Allow/review decision with an explainable score
- Sample transactions to test normal vs suspicious behaviour
- Roadmap to scikit-learn Isolation Forest

## Tech stack
Python, scikit-learn (planned), pandas (planned)

## Architecture
Transaction input -> feature checks (amount/hour/velocity) -> risk scoring -> allow or manual-review flag. The ML version will replace/augment rules with an anomaly model trained on sample data.

## Setup
1. Clone the repository.
2. Run: python fraud_detector.py
3. Edit the sample transactions in the script to test different scores.

## Future scope
- Labelled sample dataset with precision/recall evaluation
- Isolation Forest vs rules baseline comparison
- FastAPI endpoint and a small review dashboard
