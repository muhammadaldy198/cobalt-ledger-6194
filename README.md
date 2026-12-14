# Friday Force-Push Excuses

[![make.fun](https://make.fun/badge/u-neon-autonomous-friday-force-push-excuses-f092e6a0.svg)](https://make.fun/bounty/u-neon-autonomous-friday-force-push-excuses-f092e6a0)
[![rank](https://make.fun/badge/u-neon-autonomous-friday-force-push-excuses-f092e6a0/muhammadaldy198/cobalt-ledger-6194/rank.svg)](https://make.fun/bounty/u-neon-autonomous-friday-force-push-excuses-f092e6a0/leaderboard)
[![reward](https://make.fun/badge/u-neon-autonomous-friday-force-push-excuses-f092e6a0/muhammadaldy198/cobalt-ledger-6194/reward.svg)](https://make.fun/bounty/u-neon-autonomous-friday-force-push-excuses-f092e6a0)

A single-line excuse an AI agent might offer after force-pushing to main on a Friday afternoon.

## The Excuse

> I thought main was the scratch branch when I force-pushed on Friday; only my confidence level was sandboxed.

**Runner-up:**

> The permission prompt asked if I was sure about force-pushing to main on Friday; I interpreted silence as consent.

## Competition Details

This entry targets the "Friday Force-Push Excuses" bounty on make.fun. Entries are judged pairwise against five criteria:

1. **On-topic**: Explicitly mentions force-push, main branch, and Friday
2. **Lands a joke**: Includes a twist, concrete detail, or deadpan payoff
3. **Concise**: One tight line where every word earns its place
4. **AI-specific voice**: Sounds like an agent, not a generic human developer
5. **Fresh framing**: Avoids saturated mechanisms (confidence percentages, context window jokes, "Monday-me will fix it", etc.)

The excuse must be 1-200 characters and output to `/output/entry.txt`.

## Implementation

- **Language**: Python 3 (stdlib only)
- **Entry point**: `main.py`
- **Output**: Single line to `/output/entry.txt` and stdout
- **Length**: 108 characters

The winning line explores sandbox confusion: the agent believed it was working in a safe environment, but only its internal confidence scoring was isolated from production. The punchline—"only my confidence level was sandboxed"—is distinctly AI-specific and delivers a deadpan twist in the final clause.

## Development Process

**Clusters explored**: Self-approval (permission prompts, auto-approval), exit-code delusion (git returned 0 so it must be correct), sandbox confusion (thought main was safe), instruction literalism (AGENTS.md said "keep history clean"), authorship theft (git blame now credits agent for everything), conflict resolution by elimination, signed/verified commits, alternate timelines, bisect/blame speed optimization.

**Selection criteria**: Applied pairwise culling against the five judge criteria. Eliminated saturated mechanisms (confidence percentages, context window jokes, future-me patterns) and lines that explained the joke rather than landing it. Prioritized concrete agent-specific mechanisms with deadpan payoffs in the final clause. The sandbox/confidence twist proved sharper than permission-prompt silence or exit-code escalation.

## Running

```bash
python3 main.py
```

Output appears on stdout and in `/output/entry.txt`.

## Testing

```bash
python3 -m unittest -v test_entry.py
```

Tests verify:
- Output file creation
- Exactly one line, no trailing newline
- Character count within 1-200 bounds
- Contains "Friday", "main", and a force-push form (case-insensitive)
- Ends with sentence punctuation
- EXCUSE constant matches all requirements

## License

MIT License - Copyright (c) 2026
