---
name: reactnet
description: 电解液反应网络搜索——给定起始分子与目标产物（如 LEMC/LEDC/SEI 组分），自动碎片化+重组生成物种、枚举化学距离反应、构网络、用前置代价寻路给出 top-N 机理路径，并在目标不可达时返回结构化诊断以指导调参重试。需要预测某 SEI 组分形成机理、或要带成本排序的反应路径时使用。
---

# Reaction Network (electrolyte)

## When to use
- 预测某电解液/SEI 组分（LEMC、LEDC、LiF、Li2CO3…）的**形成机理路径**。
- 给定几个起始分子，问"它们能生成什么、走哪条路最省"。
- 需要按反应数（constant）或 GFN2-xTB 自由能（xtb）对路径排序。

不适用：纯文献综述、单分子性质预测、需要联网文献检索（本技能不含文献桥）。

## Tools
- `reactnet_capabilities()` → 跑前自省：可用 cost 模型、后端是否在位（energy_xtb / geometry_filter）、参考分子名、scope 预设、可调参数清单。
- `reactnet_search(start, target, scope=..., cost=..., <调参>)` → 主入口，返回统一 `ok` 信封。
- 也可直接命令行：`python run.py --start ... --target ... --json out.json`（同一引擎，结果同构）。

## Workflow
1. **先调 `reactnet_capabilities()`**：确认 `target`/`start` 用参考名还是 SMILES（SMILES 需 RDKit 后端）；若用户要能量排序，确认 `cost_models` 含 `"xtb"`（否则退回 `constant` 并说明）。
2. **解析用户意图**为 `start`（分子列表）+ `target`（一个产物）。命名分子直接用；其他用 SMILES。Xie 体系常见种子：`LiEC`（碎片化 2 步）、`H2O`/`Li+`（1 步）→ 传 `n_frag=[2,1,1]`。
3. **调 `reactnet_search`**，scope 默认 `standard`；贵操作（`cost="xtb"`、`geom_filter=true`）跑前向用户确认。
4. **读结果**：
   - `ok=true` 且 `n_paths>0`：复述 top 路径（每步反应 + cost；xtb 模式带 ΔG），引用 `coverage` 说明规模与是否触发 cap。
   - `target_reachable=false`（含 `diagnosis`）：照诊断**自动调大重试**——优先升 `pair_small_atoms`、再升 `max_bond_changes`，必要时 `max_skeletons`/`generations`/`time_budget`。把诊断里的"第一个不可达物种 / 被卡的生成反应"讲给用户。
   - `ok=false`：按 `kind`+`hint` 修正（`unresolved_input`→换名/SMILES；`backend_missing`→提示装 RDKit/激活 conda env；`invalid_args`→修 `n_frag` 长度）。
5. **出图（可选）**：传 `draw="path.svg"` 让引擎写 SVG；把路径表 + 图 + cap 说明汇总给用户。

## Guardrails（项目铁律，不可破坏）
- redox 保持 electron-free（无零原子电子物种）；不臆造反应或引用。
- 任何 cap/截断都已被引擎 log 并体现在 `coverage.caps_fired`——**如实报告覆盖是否部分**，不把部分覆盖说成全覆盖。
- 寻路边权非负（constant 或 softplus(ΔG)）；不绕过引擎自造成本。
- 缺后端即降级：无 xtb→`cost` 退 `constant`；无 RDKit→只能用参考名；引擎不崩，照常给 constant 结果。
- 贵操作（xtb 打分、几何过滤、大 `max_skeletons`/`time_budget`）跑前确认，避免长时间占用。
