# Mission: 读懂 ScienceClaw 项目代码

## Why
我要系统性地从上到下读懂整个 ScienceClaw 代码库 —— 一个基于 LangChain DeepAgents +
LangGraph 的科研智能体平台。我已经在这个仓库里动手（reactnet 工具/技能、sandbox-rnet 等
未提交改动），需要真正理解后端智能体引擎是怎么跑起来的，才能放心地改、扩展和排障，而不是
靠猜。

## Success looks like
- 能用自己的话画出「一条用户消息 → 后端 → LangGraph 智能体循环 → 流式返回前端」的完整路径
- 能指出 deepagent/ 里每个核心文件负责什么（agent / engine / runner / tools / sse_*）
- 能解释 LangGraph 的核心抽象：State、Node、Edge、agentic loop（model→tool→model 循环）
- 能说清四层工具体系（内置 / ToolUniverse / 沙箱 / 自定义 @tool）是怎么被加载并绑定到模型的
- 之后能把同样的理解扩展到前端、沙箱、任务调度、搜索微服务等其余部分

## Constraints
- 学习者是智能体框架的新手：懂 Python / LLM 基础，但没真正用过 LangGraph
- 教学语言：中文
- 每节课要短、能快速读完，落在「跳一跳够得着」的难度区间
- 一切讲解必须基于本仓库的真实代码，不能用泛泛的框架知识糊弄

## Out of scope（暂时）
- 前端 Vue 细节（先放后面）
- 运维 / 部署 / Docker 编排细节（先放后面）
- ToolUniverse 1900+ 工具的逐个细节（只讲加载机制，不讲单个工具）
