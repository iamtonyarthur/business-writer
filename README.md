# business-writer

A Claude skill that writes, rewrites and reviews business documents with the conclusion up front. It uses the Minto Pyramid and a plain narrative-memo voice.

## What it covers

Status updates, MBRs, 1-pagers, 2-pagers and 6-pagers. Updates sent by email or Slack count.

## Modes

- **Write:** interviews the author, builds an outline, drafts the piece.
- **Rewrite:** leaves a good draft alone, line-edits a sound structure, restructures the rest.
- **Review:** returns questions for the author, not verdicts.

## Rules it enforces

- Conclusion first, then 2 to 5 supporting arguments.
- Precise numbers instead of size words like "large" or "significant".
- Fixed date formats: d-mmm-yyyy, mmm-yyyy, or quarter, depending on how far out the date is.
- Active voice.
- Missing facts get a `[TK - question]` tag. A piece with any tag is not ready to send.

## Install

- **Claude.ai:** zip the repo contents (`SKILL.md`, `references/`, `scripts/`) and upload it under Settings > Capabilities > Skills.
- **Claude Code:** copy the repo to `~/.claude/skills/business-writer/`.

## Files

- `SKILL.md`: the skill and its rules.
- `references/`: step-by-step guides for each mode.
- `scripts/prose_check.py`: checks a draft against the rules. Run it with `--today d-mmm-yyyy`.

## License

MIT
