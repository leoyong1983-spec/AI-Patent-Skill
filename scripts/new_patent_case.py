"""Create a flat patent case pack for AI Patent Skill.

For the CNPC profile, file 00 is an internal interview record. The final
submitted deliverables are files 01-04.
"""

from __future__ import annotations

import argparse
from datetime import date
from pathlib import Path
import re
import sys


def configure_utf8_stdio() -> None:
    """Keep Chinese CLI output readable when the parent process expects UTF-8."""
    for stream_name in ("stdout", "stderr"):
        stream = getattr(sys, stream_name, None)
        if hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8")
            except Exception:
                pass


def normalize_case_id(value: str) -> str:
    value = value.strip()
    if not value:
        raise ValueError("case id cannot be empty")
    if not re.fullmatch(r"[A-Za-z0-9_.-]+", value):
        raise ValueError("case id may only contain letters, numbers, dot, underscore, or hyphen")
    return value


def make_standard_files(case_id: str, title: str) -> dict[str, str]:
    today = date.today().isoformat()
    header = f"# {case_id} - {title}\n\n生成日期：{today}\n\n"
    return {
        f"{case_id}_01_intake.md": header
        + """## 资料清单

- 

## 一句话方案


## 技术场景


## 现有问题


## 核心技术方案


## 需要研发确认的问题

- 
""",
        f"{case_id}_02_innovation_map.md": header
        + """| 编号 | 创新点 | 技术问题 | 技术手段 | 技术效果 | 证据来源 | 申请建议 |
| --- | --- | --- | --- | --- | --- | --- |
| I1 |  |  |  |  |  |  |
""",
        f"{case_id}_03_prior_art_matrix.md": header
        + """| 序号 | 检索平台 | 检索式 | 文献号 | 名称 | 相关点 | 区别特征 | 风险 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| D1 |  |  |  |  |  |  |  |
""",
        f"{case_id}_04_claim_layout.md": header
        + """## 独立权利要求对象


## 必要技术特征

| 编号 | 必要技术特征 | 支撑位置 | 作用 |
| --- | --- | --- | --- |
| F1 |  |  |  |

## 独立权利要求草案

一种……，其特征在于，包括：

## 从属权利要求池

| 编号 | 附加限定 | 保护目的 |
| --- | --- | --- |
| C2 |  |  |

## 规避路径检查

- 
""",
        f"{case_id}_05_specification_draft.md": header
        + """## 技术领域


## 背景技术


## 发明内容


## 附图说明


## 具体实施方式

### 实施例一


### 实施例二


### 实施例三


## 需要发明人确认的问题

- 
""",
        f"{case_id}_06_figures_plan.md": header
        + """| 图号 | 图名 | 表达内容 | 关键标号 | 制图状态 |
| --- | --- | --- | --- | --- |
| 图1 |  |  |  | 待绘制 |
""",
        f"{case_id}_07_quality_review.md": header
        + """## 高风险问题

- 

## 26.3 充分公开检查

- [ ] 

## 22.2/22.3 新颖性与创造性检查

- [ ] 

## 权利要求支撑检查

- [ ] 

## 非正常申请风险

- [ ] 

## 代理人复核重点

- 
""",
        f"{case_id}_08_handoff.md": header
        + """## 交接对象

- 发明人：
- 代理人：

## 已确认事实

- 

## AI 辅助生成内容

- 

## 未确认内容

- 

## 下一步动作

- 
""",
    }


def make_cnpc_files(case_id: str, title: str) -> dict[str, str]:
    today = date.today().isoformat()
    header = f"# {case_id} - {title}\n\n生成日期：{today}\n\n"
    return {
        f"{case_id}_00_访谈记录.md": header
        + """# 访谈记录

本文件为内部工作记录，用于沉淀多轮专利访谈、AI推断、发明人确认问题和证据缺口。最终提交材料仍以 01-04 四件套为准。

## 案件边界

- 暂定题名：
- 来源项目/资料：
- 点子触发点：
- 保密与公开状态：
- 当前目标：
- 不能外传的信息：

## 访谈轮次

### Round 0：案件边界

#### 问题

1. 

#### 回答摘要

- 

#### 本轮整理

- 已确认：
- AI推断：
- 开放问题：
- 证据缺口：

### Round 1：技术问题

#### 问题

1. 

#### 回答摘要

- 

#### 本轮整理

- 已确认：
- AI推断：
- 开放问题：
- 证据缺口：

### Round 2：技术手段

#### 问题

1. 

#### 回答摘要

- 

#### 本轮整理

- 已确认：
- AI推断：
- 开放问题：
- 证据缺口：

### Round 3：技术效果

#### 问题

1. 

#### 回答摘要

- 

#### 本轮整理

- 已确认：
- AI推断：
- 开放问题：
- 证据缺口：

## 问题-手段-效果链

| 编号 | 技术问题 | 技术手段 | 技术效果 | 证据 | 状态 |
| --- | --- | --- | --- | --- | --- |
| C1 |  |  |  |  | 待确认 |

## 候选创新点

| 编号 | 创新点 | 是否拆案 | 保护价值 | 风险 | 下一步 |
| --- | --- | --- | --- | --- | --- |
| I1 |  |  |  |  |  |

## 发明人确认清单

- 
""",
        f"{case_id}_01_中国石油职务创新成果报告.md": header
        + """# 中国石油职务创新成果报告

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

## 待确认事项

- 
""",
        f"{case_id}_02_专利申报书.md": header
        + """# 中国石油中国专利申报书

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

## 三、创新成果的先进性

## 四、创新成果的实用性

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

## 待确认事项

- 
""",
        f"{case_id}_03_技术交底书.md": header
        + """# 技术交底书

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

| 编号 | 必要技术特征 | 支撑位置 | 作用 |
| --- | --- | --- | --- |
| F1 |  |  |  |

### 从属权利要求候选

| 编号 | 附加限定 | 保护目的 | 支撑位置 |
| --- | --- | --- | --- |
| C2 |  |  |  |

## 发明人确认问题

- 
""",
        f"{case_id}_04_质量审查.md": header
        + """# 质量审查

## 1. 资料与版本

- 审查对象：
- 资料来源：
- 审查日期：

## 2. 四件套完整性检查

| 项目 | 状态 | 问题 | 处理建议 |
| --- | --- | --- | --- |
| 01 中国石油职务创新成果报告 | 待审查 |  |  |
| 02 专利申报书 | 待审查 |  |  |
| 03 技术交底书 | 待审查 |  |  |
| 04 质量审查 | 待审查 |  |  |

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

- 

## 11. 代理人复核重点

- 

## 12. 审查结论

本审查仅作为发明人和专利代理师复核基础，不构成可直接提交的法律意见。
""",
    }


def main(argv: list[str] | None = None) -> int:
    configure_utf8_stdio()
    parser = argparse.ArgumentParser(
        description="Create patent case pack files.",
        epilog=(
            "CNPC profile note: 00_访谈记录 is an internal working file; "
            "01-04 are the final CNPC/PetroChina four-pack deliverables."
        ),
    )
    parser.add_argument(
        "--profile",
        choices=["standard", "cnpc"],
        default="standard",
        help=(
            "Case pack profile. Use cnpc for PetroChina/CNPC four-pack "
            "deliverables; it also creates an internal 00 interview record."
        ),
    )
    parser.add_argument("--case-id", required=True, help="Case id, e.g. LH2-001")
    parser.add_argument("--title", required=True, help="Patent working title")
    parser.add_argument("--output-dir", required=True, help="Output directory")
    parser.add_argument("--dry-run", action="store_true", help="Show files without writing")
    args = parser.parse_args(argv)

    try:
        case_id = normalize_case_id(args.case_id)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    output_dir = Path(args.output_dir).resolve()
    if args.profile == "cnpc":
        files = make_cnpc_files(case_id, args.title.strip())
    else:
        files = make_standard_files(case_id, args.title.strip())

    if args.dry_run:
        for name in files:
            print(output_dir / name)
        return 0

    output_dir.mkdir(parents=True, exist_ok=True)
    for name, content in files.items():
        target = output_dir / name
        if target.exists():
            print(f"skip existing: {target}")
            continue
        target.write_text(content, encoding="utf-8")
        print(f"created: {target}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
