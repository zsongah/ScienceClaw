# 教学笔记 NOTES

## 学习者偏好
- **语言**：中文教学。
- **★ 深度与直觉（2026-06-16 明确反馈）**：课程不要太短！要**更详细**，并且**必须包含 intuition（直觉）内容**。
  - 直觉 = 类比 / 心智模型、「为什么这样设计而不是那样」的推理、具体 worked example（追踪一条真实请求）、
    和已知事物的对比、常见误解。不要只罗列「是什么」，要讲透「为什么 + 凭什么这么想」。
  - 深度 ≠ 一堵文字墙：用强结构（直觉框 → 机制 → worked example → 误区 → 回忆练习）把篇幅撑起来又好读。
- **接受不了泛泛而谈**：一切讲解必须基于本仓库**真实代码**（带 `文件:行` 锚点），不能用通用框架知识糊弄。
- **课程节奏**：每节课仍只聚焦一个主题/一个「赢点」，但内容要丰满、直觉到位。

## 教学策略（本工作区）
- 学习者是智能体框架新手 → 先建立心智模型，再映射到真实代码，最后做回忆练习巩固。
- 「整体通读」是目标 → 用「四层嵌套」(路由→Runner→Agent→循环) 作为贯穿主线，每节课定位自己在哪一层。
- 课程从**后端智能体引擎**起步，逐步外扩到工具/技能系统 → 前端 → 基础设施。

## 课程路线图（暂定）
- [x] L1 智能体循环（the agentic loop）—— 引擎心脏 + 四层嵌套地图
- [x] L2 拆开 `deep_agent()` 工厂：7 零件装配 + 「工具≠全部能力」aha + 行为宪法
- [x] L3 State 与消息：stateless 祛魅 + 三种消息你追我赶 + 事件重建历史 + 三重裁剪
- [x] L4 四层工具 + `@tool` 热加载：AST发现/方案C沙箱代理/DirWatcher —— **全程用学习者的 reactnet 真实代码讲**
- [x] L5 SSE 流式：两路 stream_mode + 中间件出件盘/轮询 + tool_call_id 合流（取餐号跨课回响）
- [x] L6 技能系统 & 子智能体（后端引擎收官）：SKILL.md按需加载 / CompositeBackend路由 / FilteredBackend屏蔽 / sub-agent隔离 + **六课全景收官表**
- ✅ **后端智能体引擎 6 课成体系（L1–L6 通关）**

### 模块二：沙箱隔离（学习者选向）
- [x] L7 沙箱隔离边界：backend=HTTP客户端 / 独立容器 / 共享工作区 aha / tool_runner 闭合L4 / **🏆 逐行解码学习者自己的 docker-compose.override.yml（reactnet 接线）** + 隔离的防故障税
- [ ] （沙箱候选）沙箱 Dockerfile 与依赖分层：怎么从 AIO Sandbox 派生出 sandbox-rnet（**可转动手实战**）

### 模块三：前端 Vue（学习者选向）
- [x] L8 前端消费 SSE：fetch-event-source(为何非原生) / handleEvent 分发 / **响应式「改数据→自动重画」命门** / 取餐号到像素的终点 / 渲染流水线(含 MoleculeViewer 对 reactnet)
- [ ] L9（候选）组件树 & 文件面板，或 Markdown/分子渲染流水线（对 reactnet 输出最实用）
- [ ] （其它模块）任务调度 cron / 搜索微服务

## 待确认 / 观察
- 学习者有未提交的 reactnet 改动 —— 可能后续 mission 会从「通读」转向「扩展」。届时更新 MISSION.md 并加学习记录。
- **已从代码读到的 reactnet 项目背景**（用于贴合教学，非学习记录）：reactnet 是一个反应网络/机理路径搜索引擎，
  面向**电解液分解 / SEI 体系**（分子如 LiEC/H2O/Li+/LEMC/LEDC）。引擎 `rnet` 以只读挂载在沙箱 `/opt/reaction`，
  入口 `rnet.agent_api.{capabilities, run_search}`。学习者已写两个 @tool：`reactnet_capabilities`（自省）+
  `reactnet_search`（带丰富重试规则的 docstring）。L4 已用这两个真实工具当教学例子，反响应该很贴。
  → 下次可顺势确认：mission 是否要转向「把 reactnet 能力做扎实地接进 ScienceClaw」。
