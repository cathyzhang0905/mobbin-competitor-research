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

## Review one decision at a time

1. Match the task and starting point. Compare voluntary browsing with browsing, and an interrupted task with another interrupted task. Compare exceptions separately. Do not count taps from screenshots alone.
2. Name the visible cue, such as the primary button, a preselected interval or a disabled alternative. State which choice becomes easier for which user, what it costs someone else and when the opposite design would fit. A business explanation needs a distinct observable prediction.
3. Check the exit that matters. At checkout distinguish receipt, entitlement, balance and successful task completion. In an editor check draft, cursor and retry. Record only relevant states. For loading and failures look for feedback, repeat submission and recovery. A missing capture does not prove a missing feature.
4. Apply the opposite-design test. If the explanation would also justify the opposite treatment unchanged, revise it. A test must report two distinguishable predictions. If neither result separates the explanations, specify what evidence is still needed. Do not assert measured impact.

**Worked example.** A primary top-up button with a secondary plan link may help occasional users restart a task without comparing subscriptions. Regular users could miss the cheaper long-term plan. The button may simply attract the first tap. Compare this hierarchy with equal emphasis, keeping prices and actions identical. Use occasional and recurring tasks with known costs. More correct first choices and completed tasks support decision help. Faster first taps alone support visibility. Stop if recurring users buy the wrong option more often.
