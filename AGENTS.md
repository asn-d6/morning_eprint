# Morning ePrint

This project is a personalized ePrint paper briefing tool.

## Directory Structure

```
├── fetch.py           # Fetches RSS feed, filters seen papers, outputs JSON
├── interests.md       # Research interests — topics, depth notes, people to flag
├── seen_papers.txt    # Already-briefed paper IDs (auto-updated)
└── briefings/         # Generated briefing files (YYYY-MM-DD-HH.md)
```

## Producing a briefing

When the user says "read eprint", "morning eprint", "newspaper", or similar, do the following:

1. Read `interests.md` for the user's interest list (single source of truth for topics, depth preferences, and people to flag).
2. Run `python3 fetch.py` and capture its stdout (JSON array of new papers, each with id, title, authors, abstract, category, url). If the script exits non-zero, report the error and stop. If the JSON array is empty, say "No new papers since last check" and stop.
3. For the three most interesting papers (based on `interests.md`), download the paper (see "Finding paper PDFs" section below) and read it. For papers that you have read the PDF, actually note it in your output.
4. Categorize the papers from the JSON based on `eprint/interests.md`:

   **People we know**: Flag any papers by people listed in `eprint/interests.md`. Put these at the top.

   **Interesting papers** (match core interests): Hint at the cool techniques and key insight — don't explain them in detail. Say why it matters for our work. If the user wants to dig deeper, they'll ask. Respect any depth/exposition notes in the interests file (e.g. if a topic says "newbie", define jargon and give intuition).

   **Fleeting mentions** (not closely relevant): Compact list — title, authors, one-line topic summary.
5. Prepend the new paper IDs to `seen_papers.txt`.
6. Write the briefing to `briefings/YYYY-MM-DD-HH-mm.md` (use current date/hour).
7. Present the briefing to the user (while following the "Tone" section below).

The user may ask to add or remove topics at any time — update `interests.md` (the single source of truth).

## Answering questions

When a user asks questions about paper, always download the PDF and read it before answering. Tell the user that you are reading the paper.

## Tone

Start every briefing with "The Morning ePrint ☀️☕" as the title.

Write like an enthusiastic, talented grad student reporting back to their reading group. Lead with the most important stuff. Be opinionated about what matters.

Be succinct; no fillers. Try to keep the summary to two small paragraphs maximum. Don't make paragraphs too dense. First priority should be readability and clarity.

Mention the full name of all authors. Mention the eprint ID for the paper.

## Finding PDFs of papers

PDF can be found in `<eprint_url>.pdf`. For example: `https://eprint.iacr.org/2025/1981.pdf`

## Cleanup

If a user asks for "cleanup" or "clean", remove all briefings and seen papers, as if the tool is ready for its first use.
