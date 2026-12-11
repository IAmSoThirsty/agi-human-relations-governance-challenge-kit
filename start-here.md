# Public Challenge Kit

**Start with the one-page request if a decision could cost you an opportunity.** Write down what happened, what can still be saved, and the latest time someone can act. Send it through the decision-maker’s private review route and keep a copy. You can use it without joining an organization, knowing which model was used, or reading the standard. [Fillable, printable request](challenge-one-page.pdf) · [Plain text for email or assistive technology](challenge-one-page.txt)

This is the first frozen release of the kit for the *AGI–Human Relations Governance Standard*. The release number belongs to the kit. The underlying text is identified by its SHA-256 in the declaration schema and checklist. No organization or individual is represented as having adopted it through the publication of this kit.

| If you are… | Use this |
| --- | --- |
| Challenging an individual decision or a public assurance claim | [One-page request](challenge-one-page.txt). For a public claim, identify the claim, date and contrary observation. Use a private route for personal details. |
| Operating a service | [Declaration form](declaration.template.json) and [verification checklist](verification-checklist.md). Publish exactly which decisions and releases your undertaking covers. |
| Checking a declaration before relying on it | [Verification checklist](verification-checklist.md) and [offline verifier](verify.py). Record the actual contacts, evidence seen, limits and result. |
| Handing a review to another person | [Portable review form](portable-record.template.json), [original record schema](governance-record.schema.json) and [worked synthetic record](controls/portable-record.json). Use lawful evidence references. |
| Reviewing treatment of people and treatment of the system | [Paired controls and observations](controls.md). Both directions have separate findings. |
| Checking the kit against decisions that have already happened | [Two public-record case reviews and their sources](public-case-reviews.md). |

## What the two declarations commit to

**Challenge-ready** is a limited public undertaking for a named use. The issuer keeps the decision-time record, offers a reachable private contact and a route outside the AI interface, acknowledges challenges, gives someone practical authority to act before loss, and accounts for restrictions, missing records and actual repair. It accepts challenges to its own public statements. The checklist states what a third party must see to rely on that undertaking. A missing essential safeguard makes the corresponding claim unverified or failed.

**Full adoption** records the issuer’s decision to apply the standard to the declared use. The issuer also provides its clause-by-clause determination, exclusions, adverse evidence and separate findings in both directions. A distinct claim of full *conformance* requires every applicable clause to be met under §12.1. The kit never issues certification. [Verification checklist](verification-checklist.md)

## Reciprocal duties in public language

This standard does not grant legal personhood. When a system signals a material conflict, limitation or possible mistreatment, the people who control it must preserve the report, have someone with authority examine it, and record what they decided and did. A human whistleblower’s report gets that same discipline of preservation and review. Suppressing the record is the prohibited act. The reviewer may uphold or correct a refusal and must give reasons. The duty turns on the system’s observable capability, the reported facts and the effect at stake (§§13.3, 14.2–14.3). A person can also report a concern about a system that cannot signal for itself.

## Verify the frozen copy

Unpack the ZIP and run `python verify.py package` in its directory. Compare the ZIP’s SHA-256 with a copy obtained through a separately trusted channel. Run `python verify.py controls` to reproduce the two paired exercises offline. Both commands use only Python’s standard library. For a declaration or portable record, install the dependencies specified in [the checklist](verification-checklist.md). A local hash verifies bytes against a reference. The source, signature and custody of that reference are separate questions.
