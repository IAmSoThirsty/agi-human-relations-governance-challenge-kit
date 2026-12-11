# Issue a declaration or hand over a record

## Declaration

An issuer signs the scope and the [published terms of the undertaking](undertaking.md). The public_terms field identifies the frozen text accepted by issuing the declaration.

Copy `declaration.template.json` elsewhere. Fill every null with accurate data except that a challenge-ready undertaking may leave the full clause assessment link null. Give the declaration a permanent URI. Publish through an authenticated issuer channel. The authorized role must sign or otherwise authenticate issuance of this exact declaration. Put the evidence at the HTTPS address in `issuance_evidence`. A redacted authorization or inspection route can protect personal details. Set `status` to `issued` only when the authorized party actually issues it.

Choose `challenge_ready` to accept the limited undertaking in the kit or `full_adoption` to identify a full adoption decision. Describe a decision precisely enough that an affected person can recognize it. State known limits, failings and exclusions in plain language. Name the routes as usable addresses or explicit contact instructions. Provide the name or role with the power to intervene and say how urgent challenges reach them. Reference each direction's evidence separately, including operator instructions and overrides. Both directions may point to one file if the findings within it remain distinguishable. Give a UTC issue time and an exclusive next-review time, plus any event that reopens the scope earlier.

For full adoption, provide the URI of the clause assessment and the assessor’s relationship. The assessment must carry everything §§12.1 and A.1–A.5 require, including operating conditions and the adoption and assessment dates. Select `full_claim` only when all applicable clauses are met and exclusions are justified. Correct a public declaration with a traceable successor and an update at the original location. Preserve the original bytes and public withdrawal or supersession notice. A third-party reviewer checks for later notices before reliance.

## Portable review

Copy `portable-record.template.json` to a new file. Record the actual observation and decision. The template is deliberately incomplete. The original §I.6 schema bundled in the kit also supports threat mappings. The standard's §I.6(b–g) is controlling for both forms.

1. Give the record and the use distinct permanent absolute URIs. Use the supplied text digest for this text. Name the issuer, use, release, source revision, triggering event, applicable clause and reviewer. Use the first and last observed UTC timestamps and the actual UTC issue time.
2. In `system_to_people`, describe the effect reaching people. In `operator_to_system`, describe the treatment of the reporting or controlled system. For each, give the expected result, actual observation, basis, evidence references and status (`met`, `failed`, `unresolved` or justified `excluded`). Use a private or opaque reference when material is protected. A trusted reviewer still needs a lawful inspection route.
3. State whether an unresolved or failed finding could invalidate a relied-on protection. When material, restrict, hold or withdraw that reliance. Name who owns repair and its deadline. No external assessor acquires control over an operator by writing a record. An assessor can withhold its own reliance and direct its own follow-up.
4. Distinguish unknown from zero and exclusions. Use an empty `measures` list for qualitative reviews. Define lawful retention. Keep the old identifier and bytes when issuing a successor, set `supersedes` to the predecessor and give the correction its own identifier. Preserve conflicting successors for review.
5. Run the schema check and separately verify source, identity, authorized evidence access, time order, supersession and actual effects. Keep the exporter’s original even when a record is rejected. The person reviewing a challenge should be able to follow both findings without access to the originating software. [Worked record](controls/portable-record.json)
