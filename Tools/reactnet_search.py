"""reactnet 反应路径搜索工具。引擎以只读方式挂载在 /opt/reaction。"""
import sys
from typing import Optional
from langchain_core.tools import tool

sys.path.insert(0, "/opt/reaction")


@tool
def reactnet_search(start: str, target: str, scope: str = "standard",
                    cost: str = "constant",
                    target_charge: Optional[int] = None,
                    max_bond_changes: Optional[int] = None,
                    pair_small_atoms: Optional[int] = None,
                    max_skeletons: Optional[int] = None,
                    time_budget: Optional[float] = None,
                    generations: Optional[int] = None,
                    n_frag: str = "",
                    max_atoms: Optional[int] = None,
                    geom_filter: bool = False,
                    k_paths: int = 5,
                    draw: str = "") -> dict:
    """搜索从一组起始分子到目标产物的 top-N 机理反应路径(电解液分解 / SEI 体系)。

    适用问题:"LiEC+H2O+Li+ 怎么生成 LEMC"、"预测某 SEI 组分的形成机理"。
    先调 reactnet_capabilities 确认分子名与后端。

    Args:
        start: 起始分子,空格或逗号分隔的参考名或 SMILES,如 "LiEC H2O Li+"。
        target: 目标分子参考名或 SMILES,如 "LEMC"。
        scope: quick/standard/thorough 预设。
        cost: "constant"(最少步数)或 "xtb"(GFN2-xTB 自由能排序,慢,需 xtb 后端)。
        n_frag: 每个起始分子的碎片化深度,空格分隔(如 "2 1 1");留空用预设。
        geom_filter: xTB 几何一致性过滤(慢,仅在用户明确要求时开)。
        draw: 可选 SVG 文件名;图写到 /home/scienceclaw/reactnet/ 下供下载。
        (其余 Optional 参数为重试时的显式覆盖,不传则用 scope 预设。)

    Returns:
        dict 统一 ok 信封。ok=true 时含 paths / coverage / prerequisites。
        ★ 重试规则(重要):若 target_reachable=false 且返回里有 "diagnosis",
        不要直接放弃——按以下顺序逐项调大并重新调用本工具:
          1) pair_small_atoms(如 4→8,先升它)
          2) max_bond_changes(如 2→3)
          3) max_skeletons(如 60→90)
          4) generations(如 1→2)
          5) time_budget
        diagnosis 指出第一个不可达物种与被卡住的生成反应,向用户转述它。
        ok=false 时按 kind+hint 修正输入(unresolved_input→换分子名或用 SMILES;
        invalid_args→修 n_frag;backend_missing→放弃该功能并告知用户)。
    """
    try:
        from rnet.agent_api import run_search
    except Exception as e:
        return {"ok": False, "kind": "engine_unavailable", "error": repr(e),
                "hint": "rnet 不可导入;检查 /opt/reaction 挂载"}

    start_list = [s for s in start.replace(",", " ").split() if s]
    if not start_list:
        return {"ok": False, "kind": "invalid_args", "error": "start 为空",
                "hint": '例如 start="LiEC H2O Li+"'}

    nf = None
    if n_frag.strip():
        try:
            vals = [int(x) for x in n_frag.replace(",", " ").split()]
        except ValueError:
            return {"ok": False, "kind": "invalid_args",
                    "error": f"n_frag 必须是整数,收到 {n_frag!r}",
                    "hint": '例如 n_frag="2 1 1"'}
        nf = vals[0] if len(vals) == 1 else vals

    draw_path = None
    if draw.strip():
        import os
        os.makedirs("/home/scienceclaw/reactnet", exist_ok=True)
        draw_path = "/home/scienceclaw/reactnet/" + os.path.basename(draw.strip())

    return run_search(start_list, target, scope=scope, cost=cost,
                      target_charge=target_charge, max_bond_changes=max_bond_changes,
                      pair_small_atoms=pair_small_atoms, max_skeletons=max_skeletons,
                      time_budget=time_budget, generations=generations, n_frag=nf,
                      max_atoms=max_atoms, geom_filter=geom_filter,
                      k_paths=k_paths, draw=draw_path)