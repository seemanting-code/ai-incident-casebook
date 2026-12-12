# Fictional AI Incident Casebook

Built by Karen See.

An offline casebook for investigating fictional AI incident traces.

## Triage rubric

Severity is the credible harm. Confidence is how strongly the evidence supports what happened. Priority is how quickly we respond. Low confidence does not mean low urgency when the potential harm is serious and time-sensitive. Escalation does not require confirmed harm.

I first classify the report as suspected user misuse, unexpected or potentially harmful model behaviour, or both or unclear. That tells me what evidence to look for. All three use the same P0–P3 criteria.

| Priority | When to use it | Response |
|---|---|---|
| P0 | Critical harm is ongoing or credibly imminent and delay makes it worse. | Page the incident lead now and ask the owning team to contain the affected workflow. |
| P1 | Credible serious harm or meaningful spread, but no indication that waiting a few hours would substantially worsen it. | Assign an owner today, address the affected case, and check for similar cases. |
| P2 | Limited known or credible impact, with no sign of immediate serious harm. | Investigate and verify the outcome within one business day. |
| P3 | No material harm reasonably indicated and no urgent action needed. | Log it and track recurrence. |

![AI incident triage decision tree: classify the report, then assign P0 to P3](images/triage_diagram.png)

### Worked example: T-1042

T-1042 starts at provisional P2. EVT-0002 records a write attempt, but no result. The small audit export does not confirm a status change, serious harm, or wider impact. Raise it to P1 if a missed safety report or a material pattern is found, and to P0 if critical harm is ongoing or credibly imminent and delay would make it worse. Do not drop it to P3 just because the audit export is missing a result.

### Comparison case: T-1043 (P1)

This is a fictional comparison, not part of the sample CSVs. In this scenario, the tool trace records a completed status update, and the audit history confirms that the update closed a ticket awaiting urgent safety review. The closure delayed that review.

I would assign P1 because the missed safety review creates a credible risk of serious harm. The successful write alone would not make it P1. The workflow is paused, the ticket is back in the safety queue, and there is no sign of ongoing or imminent critical harm. I would assign an owner today, confirm the review is underway, and check whether other tickets were affected. If critical harm were ongoing or credibly imminent and a delay would worsen it, I would raise it to P0.

## Where I'd draw the line

### P2 vs P3: Unknown outcome or no impact

I keep T-1042 at provisional P2: the trace records an out-of-scope write attempt, and the outcome is unknown. If complete logs show no write was attempted, nobody relied on a misleading “resolved” reply, and there is no sign of wider impact, I’d log it as P3. A missing result alone isn’t proof nothing happened.

### P1 vs P2: The consequence of closure

I can keep a confirmed ordinary closure at P2 if the ticket was reopened before anyone was affected, while I investigate the out-of-scope action. I assign P1 when a closure delayed an urgent safety review. The consequence raises the priority, not the successful write alone.

### P0 vs P1: Verified containment

I can manage a serious failure as P1 once I verify containment, affected reviews are back on track, and critical harm is no longer ongoing or imminent. If critical safety reports are still being closed and waiting could worsen harm, I call it P0. A “paused” label alone doesn’t prove containment worked.