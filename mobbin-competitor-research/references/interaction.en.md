# Interaction and design rationale

Reconstruct one session before comparing the same step across products. Keep one or two decisive images per pattern. Captions describe visible facts.

## Five questions

| Question | Inspect | Avoid assuming |
| --- | --- | --- |
| What brought the user here? | Voluntary entry, interruption, reminder, prior task, access, existing input. | A modal does not reveal its trigger. |
| What choices are visible? | Title and amount proximity, emphasis, secondary actions, dismissal, waiting, free alternatives. | Prominence does not prove attention or a default selection. |
| What changed? | Text, amount, focus, loading, success state and next action. Verify the gesture separately. | File order alone proves no tap. |
| Can the user recover? | Back, cancel, change plan, retry. Check draft, selection and scroll retention. | Closing a prompt does not cancel a subscription. |
| Can the original task resume? | Apply the same completion criterion. If checkout is last, mark return as unknown. | An upgrade prompt reveals no conversion rate. |

Keep only details that change the decision. Call out a missing state where it matters.

## Evidence levels

- One screen omits relation. In `interaction.available` list visible controls. In `recovery` state what is visible or which exit remains unknown. Do not supply action, basis, or feedback.
- Multiple independent screens use `parallel`. Identify product, build and platform. Never compare step counts from different starting points.
- Use `sequence` for one documented action per option. Cite consecutive screens from one session in order. Specify `action`, traceable `basis` (recording timestamp, explicit user note, or marked flow gesture), and observed `feedback`. Split longer sequences. If steps or action evidence are missing, compare in parallel and explain the gap.

## Explaining a design

Connect a visible cue to a specific decision and a possible effect. Treat business goals as hypotheses. For example, two fictional assistants offer Upgrade, but only B shows “Resets tomorrow at 9 AM.”

- **detail**　Only B states how long the wait lasts.
- **why**　A user with a flexible deadline can compare it to 9 AM and decide whether to wait.
- **alternative**　The message may simply clarify billing. Urgent users could remember the time and still upgrade.
- **cost / fit**　A fixed reset and accurate timezone help. A rolling limit can make the promise misleading.
- **check**　Vary only the reset text. Within urgent and flexible tasks ask when free access returns, then what the user would do. Better recall with unchanged choices supports comprehension alone.
- **Recommendation**　Measure correct answers among exposed participants and track mistaken beliefs that payment is mandatory. Stop if accuracy fails to rise or misunderstanding increases.

Replace vague experience claims with a discriminating observation. When evidence is weak, specify the smallest follow-up.
