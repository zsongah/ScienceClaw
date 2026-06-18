# ScienceClaw 学习资源

本项目站在几个开源项目的肩膀上。读懂「上游框架」是读懂本仓库的捷径 —— 仓库里的
`deepagent/` 本质上是对 DeepAgents + LangGraph 的封装与扩展。

## Knowledge — 上游框架（最高优先级）

- [LangChain DeepAgents 官方文档（overview）](https://docs.langchain.com/oss/python/deepagents/overview)
  本项目智能体引擎的直接基础。讲清了四大支柱：Planning（write_todos）、虚拟文件系统、
  子智能体（sub-agents）、持久记忆。**遇到 agent.py / runner.py 看不懂时先来这。**

- [langchain-ai/deepagents（GitHub 源码）](https://github.com/langchain-ai/deepagents)
  "batteries-included" 的智能体骨架。想知道 `create_deep_agent` 之类的函数底层做了什么，
  直接读这里的源码最准。

- [LangGraph 官方文档（overview）](https://docs.langchain.com/oss/python/langgraph/overview)
  最底层的编排框架：State / Node / Edge / 循环图（cyclical graph）。**理解「智能体循环」
  为什么能转起来，必读。**

- [Real Python: Build Stateful AI Agents with LangGraph](https://realpython.com/langgraph-python/)
  对新手最友好的 LangGraph 上手教程，用 `StateGraph → compile → invoke` 串起核心概念。
  Use for: 第一次建立 LangGraph 心智模型。

- [DataCamp: LangChain's Deep Agents — A Guide With Demo Project](https://www.datacamp.com/tutorial/deep-agents)
  带 demo 的 DeepAgents 实战讲解。Use for: 看一个最小可用的 deep agent 长什么样。

## Knowledge — 本项目依赖的基础设施

- [AIO Sandbox（GitHub）](https://github.com/agent-infra/sandbox)
  把 Browser / Shell / File / MCP 打包进一个 Docker 容器的隔离沙箱。本项目的代码执行靠它。

- [ToolUniverse（Harvard Zitnik Lab）](https://github.com/ZitnikLab/ToolUniverse)
  1900+ 科学工具的统一生态。本项目的「四层工具」中的第二层。

- [SearXNG](https://github.com/searxng/searxng) ·
  [Crawl4AI](https://github.com/unclecode/crawl4ai)
  分别支撑 `web_search` 与 `web_crawl` 两个内置工具。

## Knowledge — 本仓库内的一手资料

- `README.md` / `README_zh.md` — 架构总览、四层工具、技能系统、服务清单。
- `docs/deployment-guide-zh.md` — 部署视角下的服务协作关系。
- `ScienceClaw/backend/deepagent/` — **真正的教学一手来源**。一切讲解以这里的代码为准。

## Wisdom (Communities)

- [LangChain 官方论坛 / Discord](https://www.langchain.com/) 与
  [r/LangChain](https://www.reddit.com/r/LangChain/)
  Use for: LangGraph / DeepAgents 用法、踩坑、设计取舍的真实讨论。
- [ScienceClaw GitHub Issues](https://github.com/AgentTeam-TaichuAI/ScienceClaw/issues)
  Use for: 本项目本身的 bug、特性讨论、和维护者直接对话。

## Gaps
- 暂未找到 ScienceClaw 项目本身的「架构内部文档」（除 README 外）。`deepagent/` 内
  缺少行内架构注释，因此学习记录（learning-records）会承担「项目专属知识库」的角色。
