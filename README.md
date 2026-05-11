# Stock Briefing

A CrewAI project that generates a short stock briefing for a ticker. The crew collects stock data, summarizes market context, identifies risks, and writes a concise daily brief.

## Requirements

- Python 3.13
- uv

## Setup

```bash
uv sync
```

## Run

```bash
uv run python main.py NVDA
```

Replace `NVDA` with any ticker symbol:

```bash
uv run python main.py AAPL
```

## Project Structure

- `main.py` - CLI entry point
- `src/stock_briefing/main.py` - crew run helpers
- `src/stock_briefing/crew.py` - CrewAI crew definition
- `src/stock_briefing/config/agents.yaml` - agent configuration
- `src/stock_briefing/config/tasks.yaml` - task configuration
- `src/stock_briefing/tools/custom_tool.py` - stock data tool
