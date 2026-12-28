# Research plan and input

Write the decision, task, baseline, success state, sample, and exclusions. Start from the user's own screen when available. Compare one change against it. Explain why a cross-industry pattern transfers. Seek a contradictory case.

## Screens

Use one subfolder per session, for example `Assistant (iOS v2 run A)/01.png`. Keep versions and runs apart. Preserve ordering and review any unassigned files under 待分 before fetching. Use a fresh output directory outside the input. Replace placeholders with the skill root, output folder and input root.

```bash
python3 "<skill>/scripts/report.py" add "<output>" "<screens>"
python3 "<skill>/scripts/report.py" fetch "<output>"
```

Check picks.json against originals. Use sheets/ for orientation when present, then inspect img/ for amounts and state. For mixed research append authorized flows to the same manifest and fetch again. Do not claim hands-on testing from a gallery.

## Plans and platforms

Separate web, desktop, iOS and Android. Align country, currency, tax, individual vs team, plan, billing interval, annual total vs monthly equivalent, trial vs renewal, usage and add-ons. Preserve dated regional official links per row when allowed. Historical screens describe historical terms only. A store listing alone cannot prove current availability.

Compare voluntary entry and limit-triggered entry separately. Trace entry, tier changes, confirmation amount, payment, entitlement, task return and plan changes only as far as recorded. Separate waiting, top-ups and upgrades. Label gaps and conflicting sources in the relevant row.
