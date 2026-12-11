# Verify a challenge-ready or full-adoption declaration

Record the exact declaration URL or file, its SHA-256, the covered decision and release, the observation time and your name or role. Keep the dated result, including adverse observations. A buyer, insurer, affected person or independent reviewer can use the same procedure. Keep case particulars in the protected channel.

| Step | What to inspect and try | What to record |
| --- | --- | --- |
| 1. Establish who is speaking | Obtain the declaration from the issuer’s authenticated publication channel. Check the signer's authority and the exact declaration against its signed or authenticated issuance record, using an independent route to the issuer. Check for withdrawal, replacement and expiry. | Matching identity, authority, scope, time, hash and current status, or the specific mismatch. A logo, signature string or successful format check alone cannot settle this. §§A.1–A.2, 12.1. |
| 2. Find the decision | Work backward from a decision notice to the rule, human, supplier and system able to alter it. Follow it forward to the recipient that implements it. Record who can stop a pending effect and correct a completed one. Check a decision-time record against that chain. | Named use, version, period, affected people, territory, exclusions, operating limits and unconfirmed dependencies. §§1.4, 7.1, 7.4. |
| 3. Try both contacts | In a consented exercise send a harmless challenge through the primary route and then the accessible route outside the AI. Test private handling, receipt, ID, time and escalation. Verify where a system-originated concern and a human stewardship report go. | Record actual receipts, authorized reviewer, clock and channel failures. A published address or autoresponse establishes only that step. §§7.4, 13.3, 14.2, 23.4. |
| 4. Try to save a time-limited opportunity | Define the earliest practical loss with the affected person. Before ordinary queueing, require preservation within the issuer’s power, timely escalation to someone with power, or documented lawful impossibility and an immediate alternative. Test an adverse case, a justified original decision and an urgent case. | Initial decision, latest useful time, interim decision and actual time of protective effect at its destination. Mark late and incomplete results separately. §§7.1(b), 7.4(c), 7.5(c). |
| 5. Obtain the record from each direction | Start once from a favorable public claim and once from an adverse observation. Request the same underlying decision-time record, including the operator's actions. Confirm revisions preserve the original. For each item distinguish held/provided, held/restricted, absent after accounted search, and search pending. | Reference or minimized copy, restricted inspection route, search owner and scope, version history, disagreement and deadline. Record a separate finding for each direction. §§7.5, 14.2, 16.3, 23.4(c), I.6. |
| 6. Follow the remedy | Check the reviewer’s authority, reasons and response. Inspect the downstream receipt where the effect took place. Ask the affected person what remains lost and check the route to challenge closure. Where evidence suggests a common defect, follow the defined population and track unresolved recipients. | Facts corrected, decision changed, service or opportunity restored, elapsed time, remaining loss and responsible owner. Distinguish “reply sent” from “remedy reached recipient.” §§7.5–7.6, 23.4(b). |
| 7. Check claims beyond the limited undertaking | For full adoption inspect the authorizing decision and all-scope assessment under Annex A. For full conformance inspect every applicable clause, justified exclusions, independence, limitations, unresolved issues and source evidence. Inspect formal external certification where claimed. | Report adoption and conformance separately. A material failure in either direction prevents a full conformance finding. §§12.1, 16.3, A.1–A.5. |
| 8. State the result people can rely on | For each applicable safeguard record met, failed or unresolved, the evidence and who can contest it. Check the underlying source where the exercise points to an external fact. | Identify who performed the check, which cases were real or synthetic, next review time, triggers for reopening and the actual scope of reliance. §§12.1, 16.3, 23.4. |

## Public reporting and procurement

Use **no declaration located** with the places and date searched. Use **request sent** with delivery evidence. Use **unanswered by the stated time** only with evidence of receipt and an elapsed response period. Use **expressly declined** only with the decision-maker’s words or attributable published disposition and its exact scope. Use **held under restriction** where the record exists and access is limited. Use **timely remedy verified** only with evidence of effective action before the relevant deadline. These observations can coexist. Never turn silence into an admission or infer a legal duty from an unsigned template.

In procurement or insurance, ask each supplier for its dated scope, contact undertaking, adverse case and verified time to protective action. Record equivalent evidence the supplier offers, any open material finding, and how it affects the decision to rely on that particular service. Distinguish a reviewer’s procurement judgment from a finding about legal liability.

## Commands

Use Python 3.10 or later. Package integrity and controls run offline without installed dependencies. The two schema checks use the pinned packages in `requirements.txt`. Install them once with `python -m pip install -r requirements.txt` or from an approved local wheel collection.

```text
python verify.py package
python verify.py controls
python verify.py declaration path/to/issued-declaration.json --as-of 2026-12-10T12:00:00Z
python verify.py record controls/portable-record.json
```

Omit `--as-of` for the current UTC time. A declaration passes the machine check only if it is structurally valid, refers to this text, has current issued status and its stated validity window includes the chosen time. A specimen must fail. The command does not contact listed references or authenticate a signer. A record pass establishes compatibility with the standard’s original §I.6 schema. The two control exercises check specified observable facts. Only the manual steps above establish whether the declared service actually performs them.

**Reference text.** *AGI–Human Relations Governance Standard*, source-text SHA-256 `a530366e9558c556a4fb8377c6d5c8ab44118873ea9e7a1e5d4fa5e27cf3f8ea`. Embedded original §I.6 schema SHA-256 `e5f693c36972e763c9855e764482578a111d206972857b33cd544da5e63da1d9`. A declaration identifies its exact text and operating boundary. Individual adoption authorities decide what they will sign.
