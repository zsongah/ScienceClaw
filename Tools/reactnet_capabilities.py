"""reactnet 引擎自省工具。引擎以只读方式挂载在 /opt/reaction。"""
import sys
from langchain_core.tools import tool

sys.path.insert(0, "/opt/reaction")   # 双保险:就算 PYTHONPATH 没生效也能 import


@tool
def reactnet_capabilities() -> dict:
    """查询 reactnet 反应网络引擎的能力:内置参考分子名(EC/H2O/Li+/Na+/DME/LiEC/LEMC/LEDC...)、
    可用 cost 模型(constant 总是可用;xtb 仅在 GFN2-xTB 后端在位时)、scope 预设
    (quick/standard/thorough)以及重试时可调大的参数清单。
    在调用 reactnet_search 之前先调用本工具,确认分子名与 cost 模型可用性。

    Returns:
        dict,统一 ok 信封;含 reference_molecules / cost_models / scope_presets / backends。
    """
    try:
        from rnet.agent_api import capabilities
    except Exception as e:
        return {"ok": False, "kind": "engine_unavailable", "error": repr(e),
                "hint": "rnet 不可导入;检查 docker-compose.override.yml 的 /opt/reaction 挂载"}
    return capabilities()