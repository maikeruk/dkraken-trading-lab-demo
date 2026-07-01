# Dkraken Trading Lab — Public Demo

Dkraken Trading Lab is a personal trading research and automation project focused on exploring market data pipelines, risk rules, strategy testing, and decision-support workflows for crypto trading.

This public repository is a sanitized portfolio version of the project. It shows the architecture, technical approach, and selected demo components without exposing private trading logic, credentials, account data, or production configuration.

## What this demo shows

- Simplified trading lab architecture
- Sample market-data pipeline structure
- Example risk-management rules
- Demo backtesting workflow using sample data
- Separation between configuration, data, and strategy logic
- Documentation of product and technical decisions

## What is intentionally excluded

This public version does not include:

- API keys or credentials
- Real trading account data
- Real transaction history
- Private strategy parameters
- Production deployment configuration
- Full automated execution logic

## Project goals

The project explores how a trading research environment can combine:

- Market data collection
- Strategy experimentation
- Risk controls
- Backtesting
- Monitoring
- Repeatable decision workflows

The focus is not only automation, but building a structured system where trading decisions can be tested, reviewed, and improved over time.

## Example architecture

```text
Market Data Source
        ↓
Data Cleaning / Normalization
        ↓
Strategy Research Layer
        ↓
Risk Rules
        ↓
Backtesting / Simulation
        ↓
Reporting / Decision Support
```

## Repository structure

```text
docs/        Project documentation and architecture notes
src/         Simplified demo code
notebooks/   Demo analysis and backtesting examples
data/        Sample anonymized data
```

## Setup

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a local environment file:

```bash
cp .env.example .env
```

## Status

This is a portfolio/demo repository. It is intended to communicate the project structure, technical thinking, and implementation approach without exposing private trading operations.
