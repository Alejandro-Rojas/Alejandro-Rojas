# ML engineering lab

[Portfolio index](README.md)

## Current foundation

A dedicated RTX 3090 development worker with an Ubuntu WSL2 environment, GPU access and JupyterLab provides a separate place to experiment without interrupting LLM serving workloads.

## Reproducible project plan

Build a baseline supervised learning or time-series forecasting project with a public dataset, versioned data preparation, train/validation/test separation, a deterministic baseline, a recorded environment and evaluation metrics. For time series, split chronologically and prevent leakage from future observations.

## Engineering decisions

Start with simple models and known baselines before introducing deep learning. Track dataset provenance, model configuration, seeds and dependency versions. Compare model quality and operational cost separately. Keep notebooks exploratory and move repeatable training/evaluation into scripts.

## Status

Development environment established; end-to-end training, evaluation and deployment case studies are planned, not represented as completed work. Graduate AI/ML study provides the academic foundation.
