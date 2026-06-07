---
name: ai-patent-skill
description: Build Chinese patent disclosure and drafting workflows with Codex. Use when the user asks to mine patentable ideas during engineering work, open a new patent case/thread, write or review a Chinese patent disclosure, draft claim layouts, prepare invention patent specification drafts, compare prior art, respond to office actions, build an IPGET-like patent production workflow, produce CNPC/PetroChina deliverables such as 中国石油职务创新成果报告、专利申报书、技术交底书、质量审查, or turn engineering/code/project materials into attorney-reviewable patent packages.
---

# AI Patent Skill

Use this skill to turn technical material into a structured patent package for inventor and patent-agent review. The default jurisdiction is China unless the user says otherwise.

Default to the CNPC four-pack workflow when the user mentions 中国石油、中石油、PetroChina、CNPC、职务创新成果报告、专利申报书, or the required outputs are `01 中国石油职务创新成果报告`、`02 专利申报书`、`03 技术交底书`、`04 质量审查`.

For CNPC/PetroChina work, distinguish the **working case pack** from the **final deliverables**:

- `00_访谈记录` is an internal working file for interviews, evidence gaps, and inventor confirmations.
- `01`-`04` are the final four deliverables.
- Never call the CNPC workflow a "five-pack"; it is a four-pack plus one optional/internal interview record.

## Operating Rules

1. Treat patent work as a quality-controlled workflow, not a one-shot writing task.
2. Separate facts from inference. Mark all AI-inferred content that lacks source support.
3. Do not invent experiments, standards, performance data, prior-art results, applicant facts, or filing strategy.
4. Do not present outputs as filing-ready legal advice. Final filing text requires inventor and patent-agent review.
5. For laws, fee rules, filing rules, and current CNIPA practice, verify current sources when the answer depends on up-to-date law or policy.
6. For office-action responses, never add core technical content unless it is supported by the original application. Flag amendment-overreach risk explicitly.
7. For company template deliverables, preserve required headings and approval fields. Use "无" only when the user confirms there is no content; otherwise use "待确认" and list the missing source.
8. Keep inventor names, applicant names, completion unit, project source, patent category, and patent level consistent across all deliverables.
9. Use an interactive interview before final drafting when the invention point is not already fully documented. Ask focused questions in small batches, update the invention map after each answer, and only draft final deliverables after the main technical chain is stable.
10. Do not bypass bundled scripts because of apparent mojibake in terminal output. All bundled Markdown templates and script-generated files are UTF-8. If Chinese text displays as garbled characters, treat it as a console/code-page display problem and set UTF-8 output before rechecking.

## New-Idea Thread Mode

When the user discovers a promising idea during normal project work and asks to start a patent thread:

1. Capture the case title, source project/path, idea trigger, known public-disclosure status, confidentiality boundary, target output folder, and required final format.
2. Run the interactive interview loop from `references/interaction.md` unless the user explicitly asks to skip it.
3. Create a case pack before drafting if an output directory is available.
4. Mine the idea into problem-means-effect chains and evidence first; do not jump directly to final prose.
5. Draft the claim layout before drafting the specification or CNPC reports.
6. Produce final deliverables only after running quality review and listing inventor confirmations.

## Workflow

Run only the stages needed for the user's request.

1. **Intake**: identify technical field, source materials, confidentiality constraints, target jurisdiction, and output format.
2. **Invention Mining**: extract candidate inventions as technical problem, technical means, technical effect, necessary features, alternatives, and evidence.
3. **Prior-Art Plan**: create Chinese and English search terms and a comparison table. Use web/patent search when the user asks for current verification or novelty matters.
4. **Decision Matrix**: recommend main patent, peripheral patent, utility model, trade secret, or hold.
5. **Claim Layout**: draft a claim layout card before any full specification.
6. **Specification Draft**: draft technical field, background, summary, drawings description, and embodiments from the claim layout.
7. **Quality Review**: check sufficiency, support, novelty/creativity risks, terminology consistency, drawing numerals, abnormal-application risk, and amendment-overreach risk.
8. **Handoff**: output inventor-confirmation questions and patent-agent review points.

For CNPC/PetroChina deliverables, load `references/cnpc_deliverables.md` and produce:

1. `01 中国石油职务创新成果报告`
2. `02 专利申报书`
3. `03 技术交底书`
4. `04 质量审查`

`00_访谈记录` may be created during the workflow, but it is not a submitted CNPC deliverable.

## References

Load only the reference needed for the current stage:

- `references/workflow.md`: full step-by-step workflow and deliverables.
- `references/interaction.md`: staged inventor interview loop for discovering and sharpening patent points.
- `references/cnpc_deliverables.md`: CNPC/PetroChina four-pack output structure and field mapping.
- `references/templates.md`: disclosure pack, claim layout, specification, figure plan, and handoff templates.
- `references/quality.md`: quality review checklist for Chinese patent drafting and office-action response.
- `references/search.md`: prior-art search strategy, query patterns, and comparison matrix.

## Scripts

Use `scripts/new_patent_case.py` to create a flat case pack:

```powershell
python <path-to-skill>\scripts\new_patent_case.py --case-id LH2-001 --title "一种液氢加注站低温泄放风险识别方法" --output-dir "<project>\04_outputs\patent_cases"
```

For CNPC/PetroChina four-pack work, use:

```powershell
python <path-to-skill>\scripts\new_patent_case.py --profile cnpc --case-id LH2-001 --title "一种液氢加注站低温泄放风险识别方法" --output-dir "<project>\04_outputs\patent_cases"
```

The CNPC profile creates a working case pack: one internal `00_访谈记录` file plus final deliverable drafts `01`-`04`. The script writes UTF-8 Markdown only. It does not create legal advice, submit filings, or contact external services.
