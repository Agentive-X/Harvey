# Harvey initial legal-scope proposal

## Status

**Review-only candidate — not approved legal coverage or legal advice.**
Prepared on 2026-11-30 from the product-owner's initial scope choices.
The repository has no application source code. No jurisdiction-specific legal
analysis, risk rating, recommendation, or contract editing is authorized by this
proposal.

## Candidate scope

| Dimension | Candidate | Status / boundary |
|---|---|---|
| Jurisdiction | U.S. federal legal materials plus selected U.S. states | The state list is undecided. Do not treat "federal + selected states" as nationwide coverage or apply a state rule without a selected state and attorney-approved source set. |
| Workflow | Contract review | Candidate only; not enabled. |
| Contract type | Commercial services / SaaS agreements | Narrow further by contract form, transaction context, and whether the client is the customer, provider, or another party. |
| Evaluation data | Synthetic cases | No real customer contracts or confidential matter documents in the first evaluation phase. |
| Authorities | Public primary sources only | No licensed legal database or secondary commentary is approved. A source must be relevant to the specific matter and jurisdiction. |
| Human review | Qualified attorney reviewer not yet arranged | Legal conclusions remain blocked until an independent attorney approves the exact scope and evaluation. |

This proposal narrows the global product direction to one candidate workflow. It
does not establish which states, legal issues, clauses, or contract parties are
covered.

## Source research leads

These are source-discovery leads, not an approved legal corpus or statement of
applicability. The reviewer must confirm the current text, relevant provisions,
jurisdiction, exceptions, amendments, and effective dates. Preserve each
reviewed source version, retrieval date, exact citation, and SHA-256 hash.

- [15 U.S.C. § 7001 - U.S. House Office of the Law Revision Counsel](https://uscode.house.gov/us/usc/t15/s7001/) is an official federal statutory source concerning electronic records and signatures. It is only a conditional lead if electronic signatures or records are relevant; it does not supply a general contract-review rule set.
- [Uniform Commercial Code — Uniform Law Commission](https://www.uniformlaws.org/acts/ucc) explains the UCC's model-law context. It is **not enacted state law**. If an issue requires UCC text, the reviewer must identify and use the exact enactment and amendments from the selected state's official legislative source.
- State-specific primary authorities cannot be mapped until the user selects states. For each selected state, identify official statutes and relevant official court opinions, including the applicable version and date.
- Federal statutes, regulations, and opinions should be added only when an attorney identifies a specific federal issue relevant to the candidate contract and transaction. Do not infer federal applicability from a SaaS label alone.

## Required decisions before legal analysis

1. Select the states, and define how governing-law, venue, and choice-of-law
   terms affect routing. State coverage remains unselected.
2. Define supported agreement forms and transaction types, party position
   (customer/provider/neutral), and any industries or data types included.
3. List legal issue categories in scope and exclusions. Consider expressly
   excluding consumer terms, employment, government procurement, regulated
   industries, litigation strategy, foreign law, and matters requiring bespoke
   legal advice unless separately approved.
4. Approve an attorney-reviewed public-primary-source inventory, hierarchy,
   versioning/update process, citation requirements, and withdrawal behavior for
   stale or conflicting authorities.
5. Arrange an independent qualified attorney reviewer and record qualifications,
   independence/conflicts, exact reviewed scope/source/evaluation versions,
   authenticated decision evidence, expiry, and re-review triggers.
6. Have the reviewer author or approve synthetic expected outcomes for each
   supported issue and boundary case. The evaluation must test citations,
   missing facts, jurisdiction ambiguity, unsupported clauses, and abstention.

## Safe first-phase output proposal

Until attorney approval, restrict any future prototype to synthetic documents
and non-conclusive document handling such as clause inventory, exact quoted
passages, source links supplied for review, missing-context flags, and explicit
abstention. Do not present legal conclusions, enforceability judgments, risk
scores, negotiation advice, generated redlines, or outcome predictions. Never
sign, send, file, or represent a user.

After review, any legal issue-spotting output must identify the governing
jurisdiction assumption, quote the reviewed source precisely, show uncertainty
and missing facts, and remain subject to attorney review. A passing synthetic
test is not a legal opinion, source validation, or production approval.

## Review outcome

- Selected state list: **Pending**
- Supported contract forms and party position: **Pending**
- Attorney-approved legal issue categories and exclusions: **Pending**
- Public primary-source inventory and hashes: **Pending**
- Qualified independent attorney reviewer: **Not yet arranged**
- Independently authored synthetic expected results: **Pending**
- Legal analysis and production activation: **Blocked**

No legal coverage or implementation is approved by this proposal.
