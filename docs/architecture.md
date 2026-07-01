# Architecture Overview

This public demo shows a simplified version of the Dkraken Trading Lab architecture.

The private project contains additional logic, configuration, and experiments that are intentionally excluded from this repository.

## Simplified workflow

Market Data
↓
Data Collection
↓
Data Cleaning / Normalization
↓
Indicator Calculation
↓
Strategy Research
↓
Risk Gates
↓
Backtesting / Simulation
↓
Reporting / Decision Support

## Design principles

- Keep data collection separate from strategy logic
- Keep credentials outside the codebase
- Use paper-trading mode for experiments
- Add risk gates before any execution layer
- Make analysis reproducible through scripts and documented assumptions
