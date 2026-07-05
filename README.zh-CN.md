# MCP 服务器数据外传路径模拟器

分析 MCP 工具中哪些能读取敏感数据、哪些能发送数据，以及可能形成外传链路的位置。

## 痛点
单个工具看起来可能都合理，但 Agent 可以把“读取工具”和“发送工具”串起来。启用 MCP 服务器组合前，需要简单的数据流威胁模型。

## 为什么现在值得做
MCP 集成变多，工具链式数据外传成为企业安全审查的现实问题。

## 安装/运行
```bash
python exfil_path_simulator.py examples/tools.yaml --markdown
```

## 路线图
- 解析真实 MCP manifest。
- 输出 Mermaid 图。
- 按策略模板给出缓解建议。
