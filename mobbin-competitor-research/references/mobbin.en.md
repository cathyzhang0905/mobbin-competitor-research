# Finding screens in Mobbin

Use authorized online access only. Adapt arguments to the connected client.

1. Start with `search_flows`, then fill gaps with `search_screens` or `search_sections` for website sections. Use one short English phrase per query and at most three constraints from the brief. Set platform separately. Search for the component rather than assuming a particular treatment, e.g. `paywall with plan cards`.
2. For open samples, discover products first. Then search each named product and flow separately. Verify the returned app. Check onboarding for paywalls and permission prompts. After two query variants, try another platform only if in scope. Record gaps without substituting another product.
3. Use `standard` for screens. Use `deep` for a missing detail only with permission to spend credits. A narrower result set does not prove absence. For more results use `exclude_screen_ids` or flow `page`. For irrelevant results change the query.
4. Use `output_destination` doc and a stable, public English `task_intent` without private names or user quotes. Request 2–3 flows or up to 6 screens per search. On quota or payment restrictions show the notice, stop searching and use permitted local evidence if available.

## Original screens

Previews can omit steps. Append complete flows to picks.json without removing local entries. Replace placeholders with real values. Use a distinct lowercase ID with digits or hyphens per flow. Remove query strings from source pages. For a single screen use its screen page, short descriptive name and one item.

```json
[{"id":"sample","app":"Sample","name":"Upgrade","url":"https://mobbin.com/flows/…",
  "screens":[{"id":"screen_1","image_url":"https://mobbin.com/api/mcp/short/…"}]}]
```

```bash
python3 "<skill>/scripts/report.py" fetch "<output>"
```

Inspect each sheet under sheets/ when available. Numbers run left to right. Read small text and prices from originals in img/. Keep original files, picks.json and report.json locally as temporary links expire. img/.sources.json tracks sources and file fingerprints. Manually verify old folders before first use. Use a fresh ID or directory if the source, order or image changes. Fetch and review again.
