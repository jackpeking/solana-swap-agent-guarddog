# Solana & EVM AI Trading Agent Starter (with Pre-Trade Honeypot Protection)

A minimal, production-ready starter template showing how to wire **GuardDog (AgentTradeGuard)** as a mandatory pre-trade safety gate before executing any DEX swap or token approval.

Built for **AI coding assistants (Cursor, Claude Code, Windsurf)** and **autonomous trading bots** to prevent honeypot drainage, hidden mints, and liquidity traps (`hot-cache sub-50ms, cold path <1s`).

## Quickstart (REST API — Zero Config, 50 Free Checks/Day)

```bash
pip install -r requirements.txt
python agent_swap_guard.py
```

- Endpoint: `GET https://api.guarddog.top/v1/check?chain={chain}&target={address}&action={swap|approve}`
- Supported chains on REST: `eth`, `bsc`, `sol`, `base`
- REST verdicts: `PASS` | `WARN` | `BITE`
- Need higher/unlimited beta quota? Request an `X-ATG-Token` at https://guarddog.top/token

## Quickstart (MCP Server for Claude / Cursor / Agents)

Add to your `mcp_config.json` (MCP tool `check_address`, param `address`, chains `eth | bsc | solana`, verdicts `PASS | WARN | BLOCK`):

```json
{
  "mcpServers": {
    "guarddog": {
      "command": "npx",
      "args": ["-y", "guarddog-mcp"]
    }
  }
}
```

## Links
- GuardDog Homepage: https://guarddog.top
- Request Beta Token: https://guarddog.top/token
- Agent Discovery (`llms.txt`): https://guarddog.top/llms.txt
- A2A Agent Card: https://guarddog.top/.well-known/agent.json
- Glama MCP Listing: [![GuardDog MCP server](https://glama.ai/mcp/servers/-/guarddog-mcp/badges/score.svg)](https://glama.ai/mcp/servers/-/guarddog-mcp)
