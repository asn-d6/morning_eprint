# ☀️ Morning ePrint ☕

Your sweet cup of ePrint in the morning

## Introduction

AI-assisted briefing of [IACR ePrint](https://eprint.iacr.org/) papers, tailored to your research interests.

Works with any AI coding agent that reads `AGENTS.md` or `CLAUDE.md` (Claude Code, Codex, etc.).

## Usage

1. Edit `interests.md` with your topics, depth preferences, people to flag, and all around personalization.
2. Say "read eprint" (or "newspaper", etc.) to your agent.

Briefings are saved in `briefings/`.

## How it works

It uses the RSS feed of ePrint to fetch the newest papers. Keeps track of which papers have been read by the
user. Creates a morning briefing for any papers that haven't been read, always based on `interests.md`.

## Files

```
├── fetch.py           # Fetches RSS feed, filters seen papers, outputs JSON (stdlib only)
├── interests.md       # Your research interests (edit this)
├── seen_papers.txt    # Paper IDs already briefed (auto-updated)
└── briefings/         # Generated briefings (auto-updated)
```

## Requirements

Python 3 (stdlib only).
