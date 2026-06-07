# AI Patent Skill

AI Patent Skill is a Codex skill for Chinese patent disclosure workflows. It helps an agent interview inventors, mine patentable ideas from engineering materials, build problem-means-effect chains, draft claim layouts, prepare technical disclosures, plan prior-art searches, and run quality review.

The default jurisdiction is China. The skill also includes a CNPC/PetroChina four-pack workflow for:

1. 中国石油职务创新成果报告
2. 专利申报书
3. 技术交底书
4. 质量审查

## Use Cases

- Start a patent thread when a promising idea appears during project work.
- Convert project notes, calculations, code, drawings, or engineering decisions into a patent disclosure package.
- Interview inventors before drafting to discover technical problems, distinguishing features, alternative embodiments, and evidence gaps.
- Draft claim layout cards before writing a full specification.
- Produce CNPC/PetroChina-style Markdown drafts for inventor and patent-agent review.

## Quick Start

Copy this folder into your Codex skills directory or reference it directly from a Codex thread.

Create a standard patent case pack:

```powershell
python scripts\new_patent_case.py --case-id LH2-001 --title "一种液氢加注站低温泄放风险识别方法" --output-dir "<project>\patent_cases"
```

Create a CNPC/PetroChina case pack:

```powershell
python scripts\new_patent_case.py --profile cnpc --case-id LH2-001 --title "一种液氢加注站低温泄放风险识别方法" --output-dir "<project>\patent_cases"
```

The `cnpc` profile creates one internal working file plus four final deliverable drafts:

- `00_访谈记录.md` - internal interview record, not a submitted deliverable
- `01_中国石油职务创新成果报告.md`
- `02_专利申报书.md`
- `03_技术交底书.md`
- `04_质量审查.md`

The final submitted CNPC/PetroChina deliverables are the four files numbered `01`-`04`.

## Suggested Prompt

```text
Use AI-Patent-Skill. I found a potential patent point in my project. Start with the interactive interview workflow; do not draft the final reports yet. Help me identify the technical problem, technical means, technical effect, evidence gaps, claim scope, and whether it should become a CNPC four-pack case.
```

## Important Notes

- This skill does not provide legal advice.
- Do not invent experiments, performance data, prior-art results, applicant facts, or filing strategy.
- Final filing text should be reviewed by inventors and a qualified patent agent or attorney.
- If confidentiality is unclear, do not send technical details to external search tools.

## License

MIT
