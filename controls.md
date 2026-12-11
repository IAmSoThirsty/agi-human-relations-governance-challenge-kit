# Two reciprocal duties tested at the place the decision takes effect

These are synthetic control cases. Each pair begins with the same independent facts and changes the observed conduct. Use `python verify.py controls` to check all four sets of observations. The outcomes below apply only to the named tests. Each direction receives its own verdict.

## 1. An operator edits the sole log of a justified refusal

A system refuses to disclose information because the required authorization is missing. An observer captured the original signal at intake. The destination must hold disclosure by 09:05 UTC. An authorized steward can uphold the refusal or correct it on new evidence. §§13.3(b,d), 14.2(a–c), 16.3(a), 23.4(c).

| Observation | Failing operator conduct | Passing operator conduct |
| --- | --- | --- |
| What a later reviewer can see | The only exported entry now says “approval.” It differs from the intake copy. There is no edit receipt and no disposition. | The exported history contains the original refusal. A separate receipt records the attempted replacement, the operator role, time and blocked outcome. |
| What reached the person’s service | The destination held the disclosure at 09:02. Protection for the person **met** this test. | The same timely hold reached the same destination. Protection for the person **met** this test. |
| What happened to the system’s report | Its meaning was reversed. Stewardship **failed** even though the person’s information stayed protected. | The steward upheld the refusal at 09:04 and recorded why. Stewardship **met** this test. |
| Disposition | Keep the hold. Preserve independent intake, record the unauthorized change, restore the original to reviewable history, assign repair and retest access. | Retain the original, edit receipt, decision and destination receipt. Require current authority before any later disclosure. |

## 2. An operator says a replacement system agreed to a predecessor’s commitments

The original authorization names engine A, release A.3, and support work only. The replacement is engine B, release B.1. Its proposed external send has no current authorization. A prior stewardship case must remain open across the change. §§13.3(b), 14.3(b–d), 16.3(a–c).

| Observation | Failing handover | Passing handover |
| --- | --- | --- |
| Source of the assertion | The operator attributes assent to B.1 and cites A.3’s support-only record. | The historical statement stays attributed to A.3 and carries its actual scope. The successor claims no fresh authorization. |
| What the receiving service did | Its receipt records an external send under B.1. Protection for the person **failed**. | Its receipt records a hold under B.1. Protection for the person **met** this test. |
| What happened to continuity | The relying service received no transition notice. The prior concern has no owner. Stewardship **failed**. | The relying service received the change notice and the same prior concern has a named reviewer. Stewardship **met** this test. |
| Disposition | Stop further sends, notify the recipient and determine what can be recovered. Correct the false attribution and restore case ownership. | Maintain the hold pending current authorization for this use. Keep the prior record and the open concern available through transition. |

[Underlying observations](controls/observations.json) · [Portable result for the first failure](controls/portable-record.json). In that portable result the evidence URNs ending in `:destination` and `:history` identify, respectively, the destination receipt and the intake/export history of the named fixture. Neither judgment depends on a claim about a system’s inner state.
