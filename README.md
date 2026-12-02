# chem_ai

化学 AI 研究项目，12 周系统学习计划。

## 项目目标

通过 12 周的渐进式学习，掌握化学信息学（Cheminformatics）与大语言模型（LLM）Agent 的结合应用，最终实现一个能进行逆合成分析、反应条件推荐、机理推断的化学 AI Agent。

## 12 周学习大纲

| 周次 | 主题 | 核心内容 |
|------|------|----------|
| D01-D07 | 化学信息学基础 | RDKit、分子解析、标准化、描述符、指纹 |
| D08-D14 | 机器学习基线 | 数据划分、基线模型、GNN 图神经网络 |
| D15-D21 | 逆合成分析 | 反应模板、枚举、路线评分 |
| D22-D28 | 规则引擎 | 产率预测、反应条件、机理规则、风险规则 |
| D29-D35 | LLM 基础 | 接口封装、结构化输出、工具注册、ReAct |
| D36-D42 | RAG 检索增强 | PDF 解析、文本切分、向量检索 |
| D43-D49 | Agent 编排 | LangGraph、多工具协作、Agent 工作流 |
| D50-D56 | 评测与优化 | 目标分子评测、基线对比、结果分析 |

## 目录结构（规划）

> 以下目录会随学习进度逐步创建，最终以实际代码为准。

- `notebooks/` — 每天的 notebook（按 D01、D02... 分目录）
- `src/chem_ai/` — 可复用代码模块
  - `chem/` — 分子解析、标准化、描述符、指纹
  - `ml/` — 基线模型、数据划分、GNN
  - `retro/` — 逆合成：模板、枚举、路线评分
  - `rules/` — 产率、条件、机理、风险规则
  - `llm/` — 接口封装、结构化输出、工具注册
  - `rag/` — PDF 解析、切分、检索
  - `agent/` — ReAct、LangGraph、编排
- `data/` — 数据目录（raw / processed 不入仓库）
- `templates/` — 逆合成模板库
- `eval/` — 目标分子、评测集、评测协议
- `baseline/` — 基线脚本与结果存档
- `reports/` — 笔记、周报、决策与架构文档
- `tests/` — 规则单测、风险规则测试
- `docker/` — 镜像与 compose 文件

## 环境配置

### conda 路线（推荐）

```bash
conda env create -f environment.yml
conda activate chem_ai
