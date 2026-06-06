# Interactive Patent Interview

Use this reference when the invention point is discovered during project work or when the user only has a rough idea. The goal is to discover and sharpen patentable content through conversation before drafting.

## Core Behavior

Ask in short rounds. Do not ask for every template field at once.

For each round:

1. Ask 3-6 focused questions.
2. Explain briefly why the answers matter for patent drafting.
3. After the user answers, update:
   - confirmed facts,
   - AI inferences,
   - open questions,
   - candidate claim features,
   - evidence gaps.
4. Decide whether another interview round is needed before drafting.

Do not turn uncertain answers into final facts. Use `待确认` or `AI推断，需发明人确认`.

## Round 0: Case Boundary

Use this when opening a new patent thread.

Ask for:

- Working title or short idea name.
- Source project/path/materials.
- What triggered the idea.
- Whether the idea has been publicly disclosed.
- Whether web/patent search is allowed and whether technical details may be sent externally.
- Desired output: idea assessment, claim layout, CNPC four-pack, DOCX, or full handoff.

Output after this round:

```markdown
## 案件边界
- 暂定题名：
- 来源项目/资料：
- 点子触发点：
- 保密与公开状态：
- 当前目标：
- 不能外传的信息：
```

## Round 1: Problem Discovery

Use this to avoid drafting a solution without a real technical problem.

Ask:

- In the original project, what problem, inefficiency, risk, cost, instability, accuracy issue, safety issue, or maintenance difficulty appeared?
- Why do existing methods or common project practice fail or perform poorly?
- Who or what is affected: equipment, process, control system, operator, downstream unit, data workflow, construction, operation, or safety management?
- Under what operating conditions does the problem become obvious?
- What evidence shows the problem exists?

Output:

| Candidate problem | Scenario | Existing approach | Existing deficiency | Evidence | Confidence |
| --- | --- | --- | --- | --- | --- |

## Round 2: Technical Means

Use this to separate patentable technical means from business value or high-level intent.

Ask:

- What exactly did you change, add, remove, connect, control, calculate, sequence, or configure?
- What are the required components, steps, modules, inputs, outputs, parameters, thresholds, or control logic?
- Which features are essential and which are optional?
- Is the solution a method, device, system, process, composition, structure, software workflow, or multiple parallel objects?
- Can the solution be drawn as a block diagram, flow chart, process flow, or equipment layout?

Output:

| Feature ID | Technical feature | Required? | Role | Input/output or connection | Evidence | Claim candidate |
| --- | --- | --- | --- | --- | --- | --- |

## Round 3: Technical Effect and Mechanism

Use this to prevent unsupported effects.

Ask:

- What measurable or observable effect does each feature produce?
- Why does the feature cause that effect?
- Is there calculation, simulation, test, operating data, expert judgment, or engineering reasoning supporting it?
- What is improved compared with the old method?
- What effect should not be claimed because it is unverified?

Output:

| Feature | Mechanism | Effect | Evidence | Drafting risk |
| --- | --- | --- | --- | --- |

## Round 4: Difference and Prior Art

Use this before novelty/inventiveness analysis.

Ask:

- What similar patents, papers, products, standards, engineering practices, or vendor schemes are known?
- What do those similar solutions already disclose?
- What is the clearest difference in your idea?
- Would a competitor naturally make the same change?
- Are there keywords, competitors, applicants, equipment names, process names, or Chinese/English terms for search?

Output:

| Known reference/practice | Common features | Possible difference | Search keyword | Risk |
| --- | --- | --- | --- | --- |

If live search is not performed, label the result as `search plan only`.

## Round 5: Scope and Design-Around

Use this before claim layout.

Ask:

- What substitutions should still be covered?
- Which parameters can be broad ranges and which must be fixed?
- Can the same idea be implemented in another device, process, control logic, or software module?
- What could competitors omit or replace to avoid the claim?
- Which details are better kept as trade secrets?

Output:

```markdown
## 保护范围草案
- 独权应放入：
- 从权候选：
- 可替代特征：
- 规避路径：
- 技术秘密候选：
```

## Round 6: Company Submission Fields

Use this for CNPC/PetroChina four-pack work.

Ask only for fields not already known from project materials:

- Completion unit, parent unit, project source, project name, contract number, project manager.
- Inventors and ordering.
- Patent applicant and ordering.
- Patent category and target patent level.
- Fill-in person and phone.
- Market/economic benefit sources.
- Whether A-class patent fields apply.

Output:

| Submission field | Current value | Source | Status |
| --- | --- | --- | --- |

## Stop Criteria

Move from interview to drafting only when:

- At least one problem-means-effect chain is clear.
- Essential technical features are identified.
- Unsupported effects are labeled.
- Public-disclosure and confidentiality status are known or marked as unresolved.
- Evidence gaps are listed.
- User agrees to proceed or explicitly asks for a draft despite gaps.

If the chain is still vague, produce an `inventor confirmation list` instead of final prose.

## Conversation Pattern

Start with a concise prompt like:

```text
我先不写最终稿。先做第一轮专利访谈，只问会影响保护范围的问题。请回答下面 5 个问题；不知道的可以写“待确认”。
```

After each user answer, respond with:

```markdown
## 本轮整理
- 已确认：
- AI推断：
- 可能的独权核心：
- 主要风险：

## 下一轮问题
1. ...
2. ...
3. ...
```

Use the user's answers to discover adjacent inventions. If a new invention candidate appears, add it to an innovation map and ask whether to split a separate case.
