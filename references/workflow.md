# Patent Workflow

## 1. Intake

Collect:

- Project or technology name.
- Target jurisdiction and application type.
- Source files and confidentiality constraints.
- Known products, papers, patents, standards, or competitors.
- Desired output: disclosure pack, claim layout, specification draft, office-action analysis, or complete review pack.

Ask only when the missing answer changes the risk materially. Otherwise proceed with explicit assumptions.

If the invention point is rough, newly discovered, or only described conversationally, run `references/interaction.md` before drafting. Do not treat a one-sentence idea as enough evidence for claims or final reports.

## 2. Invention Mining

For each candidate invention, output:

| Field | Requirement |
| --- | --- |
| Technical scenario | Where the solution is used |
| Technical problem | Concrete technical problem, not business goal |
| Technical means | Structures, steps, modules, data flows, parameters |
| Technical effect | Mechanism-backed technical effect |
| Necessary features | Features likely needed in the independent claim |
| Alternatives | Replaceable sensors, algorithms, materials, topology, triggers |
| Evidence | Source file, paragraph, drawing, code path, test record |
| Unconfirmed items | Anything inferred by Codex |

Do not move to full drafting until the main candidate has at least one clear problem-means-effect chain.

## 3. Prior-Art Planning

Build a search plan before judging patentability.

- Generate Chinese keywords, English keywords, synonyms, IPC/CPC guesses, and competitor/applicant terms.
- Search exact terms first, then broader functional terms, then effect-based terms.
- Record platform, query, date, hit, why selected, and relevance.
- Compare the closest 3-8 references.

If no live search is performed, label the result as "search plan only".

## 4. Decision Matrix

Score each candidate from 0-2:

| Dimension | 0 | 1 | 2 |
| --- | --- | --- | --- |
| Technical reality | idea only | plausible design | implemented or evidenced |
| Problem clarity | vague | identifiable | concrete and verifiable |
| Distinguishing features | unclear | likely | claim-ready |
| Technical effect | asserted | logical | evidenced |
| Protection value | low | medium | high |
| Design-around difficulty | easy | moderate | hard |
| Search risk | high | medium | low |
| Disclosure sufficiency | weak | needs work | sufficient |

Recommendation:

- 13-16: priority patent.
- 9-12: draft after supplementing evidence or search.
- 5-8: hold, trade secret, or further R&D.
- 0-4: do not draft.

## 5. Claim Layout

Draft a layout card before prose.

Include:

- Independent claim object: method, device, system, medium, use, process, composition, or structure.
- Necessary technical features.
- Feature support source.
- From-claim pool and purpose.
- Design-around analysis.
- Whether parallel claims are justified.

Avoid:

- Pure effects without means.
- Optional features in the independent claim unless needed to distinguish prior art.
- Unverified parameters.
- Product names, brand names, and marketing terms.

## 6. Specification Draft

Draft only from the confirmed layout and evidence.

Minimum sections:

- Technical field.
- Background technology.
- Summary of invention.
- Brief description of drawings.
- Specific embodiments.
- Optional effects and alternatives.

Embodiments should vary something meaningful:

- Data flow: push, pull, batch, streaming.
- Trigger: threshold, event, time, model prediction.
- Architecture: local, distributed, cloud-edge.
- Structure: replaceable module, integrated module, alternative sensor/material.

## 7. Quality Review

Run `references/quality.md` after any draft.

Output:

- High-risk issues.
- Required inventor confirmations.
- Required prior-art checks.
- Suggested claim changes.
- Agent-review questions.

## 8. Handoff

The handoff pack should include:

- Disclosure pack.
- Innovation map.
- Prior-art matrix.
- Claim layout.
- Specification draft.
- Figure plan.
- Quality review.
- Unconfirmed items.
- AI usage record.
