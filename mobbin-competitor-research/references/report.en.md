# Report fields and example

Write version 5. Use lang en for English or zh-CN for Chinese. Preserve interface quotes verbatim. This fictional single-screen example shows the minimum structure.

```json
{
  "version": 5,
  "title": "Retrying an empty search",
  "date": "2026-12-01",
  "scope": "1 product, 1 screen",
  "brief": {
    "context": "Mobile search with no matches.",
    "basis": "Provided screen. Version unknown.",
    "task": "Correct a typo and find the item.",
    "selection": "One results screen. No loading state.",
    "decision": "Test keeping the previous query.",
    "method": "Check visible text. Editing is unverified."
  },
  "findings": [
    {
      "topic": "Retry",
      "t": "Sample keeps the query visible",
      "d": "The search field shows the last query.",
      "meaning": "Test whether the text helps people spot typos.",
      "limit": "Editing has not been observed.",
      "refs": [
        "own-1-01"
      ],
      "question": "How can people correct a typo?",
      "options": [
        {
          "name": "Keep the query",
          "detail": "The field still shows the previous query.",
          "why": "Seeing the previous query may help users locate the typo.",
          "cost": "There is no editing hint.",
          "fit": "Small corrections to a query.",
          "refs": [
            "own-1-01"
          ],
          "y": 5,
          "height": 20,
          "interaction": {
            "available": "Query field visible. No separate retry button shown.",
            "recovery": "No exit state captured.",
            "context": "A search with a one-letter typo returns no results."
          },
          "alternative": "The text may help people remember the search topic without helping them spot the error.",
          "check": "Show or hide the previous query on otherwise identical results pages. Ask users to recall the topic and identify the error.",
          "id": "keep-query",
          "expected": "More people identify the typo correctly.",
          "counter": "Topic recall improves but error detection does not."
        }
      ]
    }
  ],
  "table": {
    "cols": [
      "Query",
      "Retry result"
    ],
    "rows": [
      {
        "app": "Sample",
        "cells": [
          {
            "t": "Query visible",
            "refs": [
              "own-1-01"
            ]
          },
          "Not seen"
        ]
      }
    ]
  },
  "apps": [
    {
      "app": "Sample",
      "sum": "The empty state includes the query.",
      "from": "Unknown platform and date",
      "task": "Correct a query",
      "gap": "Missing edit state.",
      "shots": [
        {
          "img": "own-1-01",
          "step": "Results",
          "o": "No results",
          "change": "Only the results state was captured."
        }
      ]
    }
  ],
  "advice": [
    {
      "t": "Test retaining the query",
      "why": "It gives people a reference for corrections.",
      "refs": [
        "own-1-01"
      ],
      "fit": "Frequent small edits",
      "avoid": "Sensitive queries on shared devices",
      "test": "Use the same typo, vary only whether the field retains the query.",
      "metric": "Compare successful searches and accidental resubmissions.",
      "stop": "Pause if completion fails to improve or accidental repeats rise.",
      "supports": [
        "keep-query"
      ]
    }
  ],
  "missing": [
    "No second result."
  ],
  "lang": "en"
}
```

## Evidence for new reports

- Give each option a unique lowercase id, starting with a letter, using letters, digits and hyphens. Add interaction.context for the decision situation. Keep available and recovery factual. Make hypotheses explicit in why and alternative. Give one check and distinct observable outcomes in expected and counter. Never fill gaps with generic benefit claims.
- Each recommendation names option ids in supports. Every cited screen must belong to one of those options and every option must supply a cited screen. Inspect the actual detail manually. A shared image alone does not establish relevance.
- A sequence covers one action between two adjacent frames. Split longer paths into pairs, reusing the shared frame. In picks.json set session, platform, build and account on the group or individual screens. Use a stable anonymous session label, never personal identifiers. Mark unknown attributes honestly. If continuity is uncertain, use parallel. On the second screen store event from the original action log. Allowed kinds are recording with a timestamp, note with a specific user annotation, or marker with an explicit flow gesture. Copy action and locator exactly to interaction.action and interaction.basis. Describe the visible change in feedback. Never infer a gesture from file order.

Example metadata for a documented recording, merged into the existing group and its second screen respectively

    {"session":"run-A","platform":"iOS","build":"unknown","account":"free"}
    {"event":{"from":"own-1-01","kind":"recording","locator":"Run A 00:05","action":"Tap the query"}}

## Evidence and grouping

- Keep picks.json, img/ and report.json together. Use one apps entry and one matching table row per session. Names match the manifest. Distinguish runs with parentheses, e.g. Sample (iOS v2). Each img uses the manifest ID and original one-based position, e.g. own-1-01. step names the state, o quotes the screen and change states visible changes. Keep missing in working notes.
- For local screens use from with platform and date. Optional mask rectangles use [left,top,width,height] percentages. For imported public examples, include source_url (official HTTPS) and example on each shot. Group adjacent steps of the same example. For [Mobbin](mobbin.en.md) use the manifest url and name instead of from.
- Table cells cite their own row. Unsupported cells use a plain string such as Not seen, Unverified, Not covered or Not applicable. Document why in missing. Optional brief.sources is an array of [name, public HTTPS URL].
- Up to six findings. Cite only direct support in refs. For exceptions add contrast with d and refs. Mark compare true on each object comparing sessions of one product. Count distinct products per question, including contrasts only in the denominator. Do not count text-only sources toward scope.
- Group options by mechanism. Together their refs must cover precisely that question's refs and contrast.refs. Include [interaction evidence](interaction.en.md), why, cost, fit, alternative and check. Omit relation for a single frame. For multiple images choose parallel or sequence. Only sequence requires and permits interaction.action, basis and feedback. Use adjacent frames in one recorded run. Up to three recommendations. Each needs a stop rule and references from the analysis.

## Visuals

- For ordered decisions put a node on every finding. Use contiguous stages 1–6, at least two stages, up to two nodes per stage. Each node needs stage, title, text and supporting refs from that finding. Name the products. Optional journey_title and icon (desktop, phone, layers, calendar, tag, idea, menu, done). Omit all nodes for independent questions.
- Optional option.previews holds one or two objects with img, caption and optional box (same format as mask). Use only that option's refs. Show the first and last in sequence order. Use wide true for wide screens. Otherwise the template shows the first two or the endpoints. Optional y and height crop the first preview vertically in percentages.

## Cross-platform comparisons

Keep table for the original screen index. Add panels for separate pricing, desktop and mobile comparisons. Use unique IDs prices, entries, mobile or panel- followed by a lowercase slug. Use 2–5 columns, product first. Use matching product names and a consistent order across panels. Cite each row with a public HTTPS URL or #image-id from the same product. Keep iOS and Android separate. State market, currency and billing interval. Example panel

    {"id":"mobile","nav":"Mobile","title":"Where is the entry?","desc":"Version and source","heads":["Product","iOS","Android"],"rows":[{"cells":["Sample","Settings","Unverified"],"sources":[["Settings","#own-1-01"]]}]}

Optional take is a pair of takeaway strings, note a limitation, summary a disclosure label. Panel previews and after each allow one to three previews cited in row sources. Optional lead introduces the images. Use flow_note for version gaps. Panels with the same four or more products support linked filtering.
