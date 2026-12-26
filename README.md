# YouTube Agent Skills

A free, open-source skill pack for YouTube creators. It covers:

- Topic and competitor research
- Audience and search intent analysis
- Video briefs and outlines
- Retention-first scripts
- B-roll and shot planning
- Titles, descriptions, tags, and chapters
- Thumbnail concepts
- Upload checklists
- Shorts repurposing
- Analytics interpretation and channel experiments

## Install

Copy the `youtube-agent-skills` directory into one of these locations:

- Repository: `.github/skills/youtube-agent-skills/`
- Personal Copilot skills: `~/.copilot/skills/youtube-agent-skills/`

Then ask an agent to use `youtube-agent-skills` or start with a YouTube task such as:

> Use youtube-agent-skills to turn this rough video idea into a research brief, script, title set, thumbnail concepts, and upload checklist.

## Included files

- `SKILL.md` - Agent instructions and workflow
- `tools/title_score.py` - Free local title quality checker
- `examples/requests.md` - Example requests

## Example title check

```bash
python3 tools/title_score.py "I Tried the Free AI Workflow Everyone Uses"
python3 tools/title_score.py --json "The Complete Beginner Guide"
```

## Principles

The skill prioritizes honest, evidence-based recommendations. It does not invent audience data, sponsor claims, algorithm facts, or search-volume estimates. It asks for channel context when it matters and clearly labels assumptions.

## License

MIT. See [LICENSE](LICENSE).
