# Skills

> Official New API Skill plugins for Claude Code, Codex, and OpenClaw. Manage models, tokens, groups, balance, and ask New API usage questions directly inside your AI coding workflow.

## Overview

**Skills** are a lightweight extension protocol that allows AI editors (such as Claude Code, Codex, OpenClaw, Cursor, Windsurf, etc.) to interact with New API directly from within your coding environment — no browser or admin panel needed.

New API Skills already work in Claude Code, Codex, OpenClaw, and other Skills-compatible tools for model queries, token management, balance checks, and New API usage questions.

New API currently offers the following Skills:

  - [**newapi**](newapi.md) — User-level Skill — query models, manage tokens, view groups, check balance, and ask New API usage questions in Claude Code, Codex, and OpenClaw.
  - [**newapi-admin (Coming Soon)**](newapi-admin.md) — Admin-level Skill — channel management, user management, system configuration and more. For New API administrators.

## Supported AI Editors

All Skills work with the following AI coding tools:

| AI Editor / Coding Assistant | Type | Notes |
|------------------------------|------|-------|
| **Claude Code** | Terminal AI programming assistant | Official Anthropic CLI |
| **OpenClaw** | Self-hosted AI assistant platform | Supports Skills-based `/newapi` command workflows |
| **Cursor** | AI-native code editor | VS Code based |
| **Windsurf** | AI code editor | By Codeium |
| **Cline** | VS Code AI extension | Open-source AI coding agent |
| **Codex CLI** | Terminal AI programming assistant | Official OpenAI CLI |

> Any tool that supports the Skills protocol can use New API Skills.

## Learn More

- GitHub Repository: [github.com/QuantumNous/skills](https://github.com/QuantumNous/skills)
- New API Website: [www.newapi.ai](https://www.newapi.ai)
