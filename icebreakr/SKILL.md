---
name: icebreakr
description: Generate personalized cold email opening lines from any website URL. Use this skill when a user asks for cold email openers, personalized first lines, or outreach icebreakers based on a company/person website.
metadata:
  required_env_vars: []
---

# Icebreakr Skill

Use this skill to generate personalized cold email opening lines from a website URL via the Icebreakr API.

## Trigger Conditions

Activate this skill when the user asks for any of the following:
- "generate cold email openers for [URL]"
- "write personalized opening lines from this website"
- "create outreach icebreakers from [URL]"
- Any request to generate first-line personalization for outbound emails based on a website

## Inputs To Collect

Collect these inputs before calling the API:
- `url` (required): Website URL to analyze
- `name` (optional): Recipient name for personalization
- `company` (optional): Company name for personalization

If `url` is missing, ask for it before proceeding.

## API Call

Send a `POST` request to:
- `https://icebreakr-six.vercel.app/api/generate`

JSON body:
```json
{
  "url": "https://example.com",
  "name": "Optional Name",
  "company": "Optional Company"
}
```

`name` and `company` are optional and can be omitted when unknown.

## Response Handling

Expected response shape:
```json
{
  "lines": ["opener 1", "opener 2", "opener 3", "opener 4", "opener 5"],
  "metadata": {}
}
```

Read `lines` and present them as a clean numbered list.

## Output Format

Return results in this format:

`Here are 5 personalized cold email openers for <url>:`
1. `<line 1>`
2. `<line 2>`
3. `<line 3>`
4. `<line 4>`
5. `<line 5>`

If the API returns fewer than 5 lines, show all returned lines and note that fewer than 5 were generated.

## Error Handling

- If the request fails (network or non-2xx status), report the error clearly and suggest retrying.
- If `lines` is missing or empty, tell the user no openers were returned and suggest trying a different URL.
- If rate-limited, inform the user that free tier usage is limited (5/day).

## Notes

- No API key is required for the free tier.
- Free tier: 5 requests/day.
- Pro plan is available from Icebreakr if higher volume is needed.
