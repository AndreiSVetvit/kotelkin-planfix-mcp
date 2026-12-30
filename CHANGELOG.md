# Changelog

## v0.1.4 (2026-12-30)

- Check local settings with `planfix-mcp-preflight --offline` before connecting to Planfix. The default preflight still tests access online.
- Link the package homepage and Russian setup guide to the task walkthrough on [1planfix.ru](https://1planfix.ru/mcp/kotelkin-planfix-mcp.html).

## v0.1.3

- Clarify the published `v0.1.2` baseline and link to GitHub Releases.
- Add a short clone/install, smoke/preflight, and Codex STDIO path with a safe read-only first scenario.
- Refresh the Q4 2026 roadmap and public release checklist; keep the existing 58-tool contract unchanged.

## v0.1.2

- `planfix_task_get` accepts optional comma-separated `fields` and forwards it to `GET /task/{id}`, so clients can read selected values back from Planfix; omitting it preserves the existing request.
- Constrain the MCP Python SDK to `<2` until the server is migrated: SDK 2 removes the `mcp.server.fastmcp` import used by this project.

## Public baseline (v0.1.0)

- Prepared the clean MCP baseline for a public-facing repository:
  - renamed the Python distribution to `kotelkin-planfix-mcp`;
  - renamed the import package from `src` to `planfix_mcp`;
  - renamed the MCP server display name to `kotelkin-planfix-mcp`;
  - kept the CLI entrypoint `planfix-mcp-server`;
  - rewrote `README.md` for external users;
  - added MIT license;
  - added GitHub Actions smoke workflow.
- Ported MCP-only stability improvements from later internal history:
  - optional OS keyring credential setup;
  - status-change pacing;
  - status lookup fallback inputs;
  - DataTag payload normalization.
- Ported MCP-only extended REST coverage:
  - expanded local smoke coverage from 22 to 58 registered tools;
  - added project, directory, process/object, checklist extension, global comment, and custom-field tools;
  - added custom-field get fallback behavior;
  - added extended manual QA payload examples.
- Tightened release-readiness metadata and documentation:
  - refreshed docs alignment snapshot to Planfix swagger `1.5.7`;
  - updated package license metadata and project URLs;
  - removed legacy license classifier that conflicts with modern license expressions;
  - added build artifact ignores;
  - added wheel build to CI.
- Added product hardening tests and testability improvements:
  - added `pytest` dev extra;
  - added unit tests for configuration, client helpers, HTTP request handling, retry behavior, and MCP tool registration;
  - allowed `PlanfixClient` to accept an injected `httpx` transport for local tests without live Planfix calls;
  - added unit tests to CI.
- Added a reusable live QA runner:
  - `planfix-mcp-live-qa-basic` runs task and optional comment checks through the MCP STDIO server;
  - credentials stay in environment variables or OS keyring;
  - no token is stored in the repository.
- Added extended live QA coverage:
  - `planfix-mcp-live-qa-extended` exercises broad real-account MCP flows through STDIO;
  - covers task writes, status/date/assignee updates, comments, DataTags, checklists, projects, directories, processes, objects, and custom fields;
  - keeps permanent custom-field creation behind `PLANFIX_LIVE_QA_CONFIG_WRITES=1`.
- Added public-release documentation:
  - Russian default README and English README;
  - English and Russian user guides;
  - English and Russian public release checklists;
  - security policy, contributing guide, issue templates, and pull request template.

## v0.1.0-mvp

- Implemented Planfix MCP server with 22 tools.
- Aligned endpoints with official Planfix REST docs.
- Added environment-based config and async HTTP client.
- Added preflight check script (`planfix-mcp-preflight`).
- Added local tool registration smoke check (`planfix-mcp-smoke`).
- Added swagger alignment check (`planfix-mcp-swagger-check`).
- Added Russian docstrings for all tool functions.
- Added optional `silent` support for write operations.
- Added manual QA guide (`MANUAL_QA_22_TOOLS.md`).
