# 起点：智能体框架新手，目标是通读 ScienceClaw 后端引擎

学习者自述对核心技术栈（LangChain / LangGraph / DeepAgents）「刚接触」—— 懂 Python/LLM
基础，但没真正用过 LangGraph。目标是**系统性通读整个代码库**，从**后端智能体引擎**起步。

这设定了教学下限：不能假设其了解 State/Node/Edge/agentic-loop 等概念，每个抽象都要从零
讲起，并立刻映射到本仓库真实代码。

**影响后续：** 课程主线用「四层嵌套」(路由→Runner→Agent→循环) 串联；先打概念地基，再
深入单个文件。等学习者能复述循环机制、能定位 `create_deep_agent` / `agent.astream` 的区别
后，再进入 L2（工厂装配）。

**待观察：** 仓库里有未提交的 reactnet 工具/技能 + sandbox-rnet。若后续学习者透露真实意图
是「给项目加 reactnet 能力」，mission 可能从「通读」转向「扩展」——届时需确认并更新
[[MISSION.md]]。
