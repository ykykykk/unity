---
name: manage-unity-scene
description: Inspect and edit live Unity Editor scenes, scripts, prefabs, and runtime state through unityMCP using dynamic tool-group minimization, batching, and safe C# execution.
---

# Unity Editor Live Scene Management

Use the configured `unityMCP` server (`http://127.0.0.1:8080/mcp`, CoplayDev `mcp-for-unity`) for live Unity Editor work; keep [prepare-unity-assets](../prepare-unity-assets/SKILL.md) for offline texture/video preprocessing.

## Thin-MCP Workflow (Dynamic Group Minimization)

`unityMCP` exposes per-session dynamic tool visibility via `manage_tools`. Keep the active tool surface narrow:

1. Start by calling `manage_tools(action="list_groups")` (or `sync` if the Editor's MCP window already configured groups).
2. Keep only `core` active by default; activate `scripting_ext` on demand when C# evaluation is needed, and deactivate unused domain groups (`vfx`, `probuilder`, `ui`, etc.) when done.
3. Prefer `batch_execute` for multi-step Editor actions or `execute_code` (with `safety_checks=true`) for in-memory C# Editor/Runtime operations instead of many single-property round-trips.
4. Use `unity_reflect` / `unity_docs` only when API signatures or component properties are uncertain.
5. Verify script compilation, runtime errors, and execution results via `read_console` (filter by error/warning) after edits or domain reloads.

## Safety & State Boundaries

- Inspect the active scene and target GameObjects before modifying transforms, components, or materials; preserve unrelated scenes, prefabs, and assets.
- Do not modify `Packages/manifest.json` or project-wide settings unless explicitly requested.
- Distinguish unsaved Editor scene state from saved `.unity` scene files; save explicitly only when requested or required by the deliverable.
