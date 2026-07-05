# MCP Server Data Exfil Path Simulator

Model which MCP tools can read sensitive data, which can transmit data, and where risky chains exist.

## Pain point
Even when individual tools look reasonable, an agent can chain a read-capable tool with a send-capable tool. Reviewers need a simple threat-model diagram before enabling a server bundle.

## Why now
MCP security concerns are rising with widespread agent integration. Tool-chain data flow is a concrete review question for enterprise adoption.

## Install / Run
```bash
python exfil_path_simulator.py examples/tools.yaml --markdown
```

## Example
The simulator reports source tools, sink tools, and every source-to-sink path with severity.

## Self-check
```bash
python -m unittest discover -s tests
python exfil_path_simulator.py examples/tools.yaml --markdown
```

## Roadmap
- Parse real MCP manifests.
- Emit Mermaid diagrams.
- Add mitigations by policy template.
