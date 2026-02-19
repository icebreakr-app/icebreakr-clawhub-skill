# Icebreakr OpenClaw Skill

Generate personalized cold email opening lines from any website URL using the Icebreakr API.

## What it does

- Takes a target website URL
- Optionally takes a recipient name and company
- Calls Icebreakr API and returns up to 5 personalized opening lines

API endpoint used:
- `POST https://icebreakr-six.vercel.app/api/generate`

Free tier notes:
- No API key required
- 5 requests/day
- Pro available for higher usage

## Skill folder contents

- `SKILL.md` - OpenClaw/ClawHub skill instructions and trigger behavior
- `icebreakr.py` - Executable Python script that calls the API
- `README.md` - This file

## Install in OpenClaw

1. Copy this `icebreakr/` folder into your OpenClaw skills directory.
2. Ensure OpenClaw can discover skills from that location.
3. Restart or reload OpenClaw if required.

## Agent usage examples

Use prompts like:
- `Generate cold email openers for https://example.com`
- `Create personalized outreach icebreakers for https://acme.com for name Sarah at Acme`

The skill should collect:
- Required: `url`
- Optional: `name`, `company`

## Script usage

Run with `uv`:

```bash
./icebreakr.py https://example.com
```

With optional fields:

```bash
./icebreakr.py https://example.com --name "Sarah" --company "Acme"
```

Or explicitly:

```bash
uv run --script icebreakr.py https://example.com --name "Sarah" --company "Acme"
```

## Example output

```text
Here are 5 personalized cold email openers for https://example.com:
1. ...
2. ...
3. ...
4. ...
5. ...
```
