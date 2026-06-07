# CNPC/PetroChina Four-Pack Deliverables

Use this reference when the user needs outputs for 中国石油 / 中石油 / PetroChina / CNPC patent submission workflows, especially:

1. `01 中国石油职务创新成果报告`
2. `02 专利申报书`
3. `03 技术交底书`
4. `04 质量审查`

These four files are the final submitted deliverables. `00_访谈记录` is only an internal working file and must not be counted as a fifth deliverable.

The structure below is distilled from user-provided reference files:

- `01 中国石油职务创新成果报告.doc`
- `02 专利申报书.doc`
- `03 技术交底书.docx`

## Core Rule

Draft the four-pack from source evidence, not from assumptions. Mark unsupported content as `待确认` or `AI推断，需发明人确认`. Use `无` only when the user or source material confirms no content exists.

Do not call the workflow a "CNPC five-pack". The script may create five working files only because `00_访谈记录` preserves the interview trail; the CNPC deliverables remain the four files numbered `01`-`04`.

## Encoding and Script Use

All Markdown files in this skill are UTF-8. The `scripts/new_patent_case.py` generator writes UTF-8 Markdown with Chinese headings and should be used to initialize case packs when an output directory is available.

If Chinese filenames or content appear as mojibake in a terminal, assume a console/code-page display issue first. Recheck with UTF-8 output before concluding that the template or script is corrupted. Do not handwrite replacement templates merely because a terminal printed garbled Chinese.

Keep these fields consistent across all deliverables:

- Innovation / patent title.
- Completion unit and parent unit.
- Project source, project name, contract number, and project manager.
- Inventor names and ordering.
- Applicant names and ordering.
- Patent category: invention, utility model, design, or dual filing if explicitly justified.
- Patent level: A/B/C if the user's company process requires it.
- Public-disclosure status.
- Technical field, maturity, and innovation type.

## New Thread Intake

When the user says they found a good idea during project work, start with a short intake:

| Field | Requirement |
| --- | --- |
| Case title | Working title, not marketing slogan |
| Source project/path | Where the idea was discovered |
| Idea trigger | What observation, defect, design choice, or result caused the patent idea |
| Evidence | Source files, figures, calculations, tests, meeting notes, code, drawings |
| Confidentiality | Whether web search or external tools are allowed |
| Disclosure status | Publications, bids, papers, conferences, drawings sent externally, product use |
| Inventor/applicant info | Names, ordering, units, phone, patent applicant |
| Output location | Project patent output folder |
| Final format | Markdown draft, DOCX, or template-filled Word files |

If confidentiality is unclear, do not send technical details to web search or external services. Use anonymized search terms or ask for permission.

## Recommended Drafting Order

1. Interactive interview and evidence inventory. Record this in `00_访谈记录` if a case pack is created.
2. Invention mining: problem-means-effect chains.
3. Prior-art search plan and, if approved, live search.
4. Decision matrix: patent, utility model, trade secret, hold, or split cases.
5. Claim layout card.
6. `03 技术交底书` technical draft.
7. `01 中国石油职务创新成果报告`.
8. `02 专利申报书`.
9. `04 质量审查`.
10. Final DOCX render and manual/template conformance check when Word output is required.

`00_访谈记录` is an internal working file. The final submitted deliverables remain the four-pack unless the user asks to include the interview record.

## 01 中国石油职务创新成果报告

Preserve these sections:

```markdown
# 中国石油职务创新成果报告

## 0. 封面信息
- 创新成果名称：
- 完成单位：
- 所属单位：
- 申报日期：

## 一、基本信息
- 创新成果名称：
- 拟申报知识产权类别：申请专利 / 认定技术秘密 / 计算机软件著作权登记
- 创新成果完成单位（所属二级单位）：
- 所属单位（局级单位）：
- 所属课题来源：国家 / 集团公司 / 股份公司 / 专业公司 / 所属单位 / 其他 / 无
- 所属课题名称：
- 课题编号（合同号）：
- 所属课题经理：
- 创新成果所属技术领域：
- 创新成果成熟度：理论研究与设计阶段 / 实验室及小试阶段 / 中试阶段 / 工业应用阶段
- 创新成果类别：原始创新 / 集成创新 / 引进消化再创新
- 创新成果完成人及排序：
- 填报人及电话：

## 二、创新成果简介
### 1. 技术背景
### 2. 解决的技术问题
### 3. 解决该技术问题的现有技术方案
### 4. 本创新成果的总体技术方案
### 5. 达到的效果
### 6. 适用范围与应用前景

## 三、获得知识产权的可能性
### 1. 公开情况
### 2. 新颖性
### 3. 创造性

## 四、申报知识产权的必要性
### 1. 创新成果相关市场的竞争情况
### 2. 创新成果的市场需求及前景
### 3. 竞争对手可能使用或依赖该创新成果的程度
### 4. 竞争对手开发实施替代技术的难易程度

## 五、拟获取知识产权类型的适当性
### 1. 反向工程、拆卸、测绘、分析破解难易程度
### 2. 控制创新成果相关技术信息知悉范围的难易程度
### 3. 获得专利授权后竞争对手规避难易程度

## 审核意见
- 所属课题经理意见：
- 所属二级单位科技管理部门审核意见：
- 主管领导意见：
```

Writing guidance:

- Use concise engineering language.
- Tie every effect to a feature or mechanism.
- Do not assert "未公开" unless the user confirms disclosure status.
- If novelty search was not performed, write "基于现有资料初步分析，完整检索待补充".

## 02 专利申报书

Preserve these sections:

```markdown
# 中国石油中国专利申报书

## 0. 封面信息
- 申报专利名称：
- 完成单位：
- 所属单位：

## 一、基本信息
- 申报专利名称：
- 申报专利类别：发明 / 实用新型 / 外观设计
- 创新成果完成单位（所属二级单位）：
- 所属单位（局级单位）：
- 所属课题来源：
- 所属课题名称：
- 课题编号（合同号）：
- 所属课题经理：
- 创新成果所属技术领域：
- 创新成果成熟度：
- 创新成果类别：
- 专利申请人及排序：
- 专利费用分摊情况：
- 发明人（设计人）及排序：
- 拟申报专利级别：A类 / B类 / C类
- 申报国外专利计划：
- 填报人及电话：

## 二、业务需求
说明创新成果对公司主营业务、新兴业务、工程项目或技术储备的支撑作用。

## 三、创新成果的先进性
说明理论方法、关键/共性技术难题、主要技术指标、总体技术水平，以及与同类技术的对比。

## 四、创新成果的实用性
说明降本增效、改善性能、增加产品附加值、节能减排、战略储备影响，以及A/B类专利所需预期经济社会效益。

## 五、市场竞争格局
### 1. 创新成果相关市场的竞争情况
### 2. 创新成果的市场需求及前景
### 3. 竞争对手可能使用或依赖该创新成果的程度
### 4. 竞争对手开发实施替代技术的难易程度
### 5. 市场格局、目标市场与规模、竞争对手情况及近三年同类技术市场占有情况

## 六、反向工程等难易程度
### 1. 进入市场后被拆解、测量、分析破解或仿造的难易程度
### 2. 授权后竞争对手规避专利的难易程度
### 3. 取得专利权后发现或证明他人侵权的难易程度

## A类专利事项及其他需说明事项
- 标准必要专利：
- 明显侵权案例：
- 对主营业务、新兴业务、行业地位、品牌声誉的重大影响：
- 具体说明：
```

Writing guidance:

- The "业务需求" section can be business-oriented, but the patent basis must remain technical.
- Market size, economic benefit, social benefit, competitors, and market share require source evidence or `待确认`.
- If the patent level is B, still keep A-class fields as `不适用` unless the company template requires blank fields.

## 03 技术交底书

The provided reference follows a specification-like structure. Use it as the patent-agent technical base:

```markdown
# 技术交底书

## 摘要

## 附图
- 图1：
- 图2：

## 发明名称

## 技术领域
[0001]

## 背景技术
[0002]
[0003]

## 发明内容 / 实用新型内容
### 要解决的技术问题
### 技术方案
### 有益效果

## 附图说明
- 图1为……
- 图2为……

## 具体实施方式
### 实施方式1
### 实施方式2
### 替代实施方式

## 权利要求建议
### 独立权利要求对象
### 必要技术特征
### 从属权利要求候选

## 发明人确认问题
```

Writing guidance:

- Use reference numerals consistently if figures exist.
- Do not invent process parameters, equipment numbers, software modules, or measured effects.
- Include alternatives and equivalents only when technically plausible and supported by source material or explicitly labeled as inventor confirmation.

## 04 质量审查

The quality review is a required deliverable, not an internal note. Include:

```markdown
# 质量审查

## 1. 资料与版本
- 审查对象：
- 资料来源：
- 审查日期：

## 2. 四件套完整性检查
| 项目 | 状态 | 问题 | 处理建议 |
| --- | --- | --- | --- |

## 3. 事实支撑矩阵
| 结论/特征/效果 | 所在文件 | 支撑材料 | 是否充分 | 待确认 |
| --- | --- | --- | --- | --- |

## 4. 权利要求与说明书支撑检查
| 权利要求特征 | 技术交底书支撑位置 | 图纸支撑 | 风险 |
| --- | --- | --- | --- |

## 5. 新颖性与创造性风险
- 检索状态：
- 最接近现有技术：
- 共同特征：
- 区别特征：
- 实际解决的技术问题：
- 创造性论证风险：

## 6. 充分公开与可实施性
- 输入、处理、输出是否完整：
- 结构/连接/数据流/控制关系是否清楚：
- 关键参数是否有范围或选择规则：
- 技术效果是否有机理或证据：

## 7. 保密与公开风险
- 已公开情况：
- 外部披露风险：
- 是否适合联网检索：

## 8. 非正常申请与模板风险
- 是否只有效果没有技术手段：
- 是否机械拆案：
- 是否与项目事实脱节：
- 是否存在夸大市场/效益：

## 9. 高风险问题
| 风险 | 位置 | 原因 | 修改建议 |
| --- | --- | --- | --- |

## 10. 需要发明人确认

## 11. 代理人复核重点

## 12. 审查结论
```

Never conclude that the application is filing-ready. Use wording such as "可作为发明人和专利代理师复核基础".

## Final DOCX Handling

When the user needs `.docx` deliverables:

1. Draft Markdown first unless the user provides editable Word templates and asks for direct fill.
2. Convert or render each final deliverable to DOCX.
3. Verify headings, tables, page breaks, and Chinese punctuation before final delivery.
4. Keep the original reference Word files unchanged.
