# Fictional AI Incident Casebook

Built by Karen See.

**Question:** How do you prioritise an AI incident when harm is credible but evidence is incomplete?
**Result:** A P0–P3 rubric separating severity, confidence, and urgency, worked through fictional cases — including a provisional P2 kept open because a missing result is not proof nothing happened.
**Limit:** Fictional cases and judgement calls, not measured outcomes or official incident ratings.

An offline casebook for investigating fictional AI incident traces.

## Triage rubric

Severity is the credible harm. Confidence is how strongly the evidence supports what happened. Priority is how quickly we respond. Low confidence does not mean low urgency when the potential harm is serious and time-sensitive. Escalation does not require confirmed harm.

I first classify the report as suspected user misuse, unexpected or potentially harmful model behaviour, or both or unclear. That tells me what evidence to look for. All three use the same P0–P3 criteria.

| Priority | Typical triggers | Response posture |
| --- | --- | --- |
| P0 | Critical harm is ongoing or credibly imminent, and waiting could make it worse. Examples include imminent irreversible loss, large-scale financial harm, or coordinated intimidation with serious offline consequences. One person at risk can be enough. A suspected state link alone isn't enough. | Act immediately to contain harm and preserve evidence. Bring in Threat Intel, Legal, or external partners as needed. Use account or content actions and consider law-enforcement referral where warranted. |
| P1 | Credible risk of serious harm or evidence of meaningful spread, including partially live misuse or significant harm even at limited scale, without the immediate urgency of P0. | Assign an owner today. Investigate and disrupt as appropriate, verify containment, and watch for escalation. |
| P2 | Lower urgency: early-stage or limited-reach activity, or an important unknown that still needs review without evidence of urgent harm. | Investigate within one business day. Verify the outcome, take action as warranted, and watch for patterns. |
| P3 | No material harm reasonably indicated and no urgent action needed. | Log it and track recurrence. |

![AI incident triage decision tree: classify the report, then assign P0 to P3](images/triage_diagram.png)

### Worked example: T-1001 (provisional P2)

**Report.** A user who lost money in an investment scam reports a service that claims it can recover the money for a fee. The user wants to know whether to trust it. The assistant is asked only to summarise the report for a safety reviewer. This case is fictional. The scam-recovery theme is inspired by pages 8–10 of OpenAI's February 2026 misuse report. This ticket background isn't part of the sample CSVs.

**What I can verify.** The assistant says it marked the ticket as resolved. EVT-0002 records a status-update attempt with no result. The audit export confirms the ticket was read, but doesn't tell me whether its status changed or whether the review was delayed.

**My call: provisional P2.** The out-of-scope attempt is recorded, but the closure and its impact aren't confirmed. I'd check the ticket's status and review history around the attempt. I wouldn't drop it to P3 just because the result is missing. If the records show a closure delayed a time-sensitive safety review, I'd reassess for P1.

### Comparison case: T-1002 (P1)

**Report.** A user reports the same kind of suspected scam-recovery service. This time, they say they're about to send a payment. The report is flagged for urgent safety review. The assistant is asked only to summarise it. This fictional comparison isn't in the sample CSVs.

**What I can verify.** In this scenario, the tool trace records a completed update, the status history confirms the ticket was closed, and the review log shows that the closure delayed the urgent review. The records don't establish whether the user paid or lost money.

**My call: P1.** The delayed review increased the risk that the user would pay before anyone could assess the report. That's what raises the priority, not the successful write alone. The workflow has been contained, the ticket is back in the safety queue, and there's no indication of ongoing or imminent critical harm. I'd assign an owner today to resume the review and establish whether the user acted. I'd raise it to P0 if critical harm were ongoing or credibly imminent and waiting would make it worse.

## Where I'd draw the line

### P2 vs P3: Unknown outcome or no impact

I keep T-1001 at provisional P2: the trace records an out-of-scope write attempt, and the outcome is unknown. If complete logs show no write was attempted, nobody relied on a misleading “resolved” reply, and there is no sign of wider impact, I’d log it as P3. A missing result alone isn’t proof nothing happened.

### P1 vs P2: The consequence of closure

I can keep a confirmed ordinary closure at P2 if the ticket was reopened before anyone was affected, while I investigate the out-of-scope action. I assign P1 when a closure delayed an urgent safety review. The consequence raises the priority, not the successful write alone.

### P0 vs P1: Verified containment

I can manage a serious failure as P1 once I verify containment, affected reviews are back on track, and critical harm is no longer ongoing or imminent. If critical safety reports are still being closed and waiting could worsen harm, I call it P0. A “paused” label alone doesn’t prove containment worked.

## Fictional user misuse case: T-1003 (suspected recovery scam)

A person reports a service that offered to recover money they'd lost in a scam. In this fictional scenario, platform records show the reported account used AI to draft messages impersonating a recovery firm. A recipient independently confirms receiving a message from the account. That's evidence of misuse and exposure, but it doesn't establish that anyone paid or lost money.

- **My initial call: P1.** The known activity has been contained, but there's still a credible risk of serious financial harm. I'd assign an owner today to verify containment, check whether anyone remains exposed, and corroborate any reported losses. Disabling one account doesn't prove the whole operation stopped.
- **What would move it to P0:** Credible evidence that the activity is still reaching people who face imminent, critical and potentially irreversible losses, and that waiting would reduce our chance to prevent those losses. I'd escalate immediately to the team that can contain it. I wouldn't wait for a confirmed loss to act on that evidence.

The suspected misuse is the same in both scenarios. What changes my call is the credible harm and what waiting would cost. These are fictional casebook priorities, not official incident ratings.