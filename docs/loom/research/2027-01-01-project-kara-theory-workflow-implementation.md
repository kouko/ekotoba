---
title: "Kara: parameterized face controls, prompt compilation and agent tools"
type: loom-research
status: concluded
created: 2027-01-01
updated: 2027-01-01
tags: [loom/research, appearance-design, agents, implementation]
---

# Kara: parameterized face controls, prompt compilation and agent tools

## Question and method

How do face controls and hairstyle menus become prompts and model requests, and what does the agent-facing interface actually control? Snapshot: `2f1d86aa40a5ec8ab2263f9846bd019457fdef56`; package version 1.6.1; inspected 2027-01-01. Read the prompt builder and selected connected sections of UI, MCP bridge, server, Comfy adapter and mock tests. The large UI was sampled around relevant functions, not audited in full.

No application, MCP server, model workflow, provider call or test was executed. This study concerns mechanism and scope, not security testing or production readiness.

## Design rationale and theory status

Kara externalizes appearance into editable controls. Its deterministic drawing gives immediate geometric feedback, while menu text and reference images steer a generative model. Our classification is parameterized authoring plus prompt compilation, not an autonomous art director.

The UI geometry is an authored schematic. Nothing in the inspected path establishes medically measured face proportions, a face/hair suitability theory or a learned preference model. The UI's face-pack explanation itself warns that model output may follow the schematic loosely.

## Architecture

| Module | Role | Important distinction |
|---|---|---|
| data/options.json | Menus, prompt fragments, slider words and preset control positions | Vocabulary/control data, not a compatibility knowledge base |
| public/app.js | Editable face drawing, control state, preview and history | Deterministic UI geometry differs from model output |
| lib/prompt.js | Normalize selections and compose prompt/reference instructions | Text compilation; no image inference |
| server.js | Preview versus generation routes, sizes, references and workflow choice | Exposes separate planning and execution actions |
| lib/comfy.js | Fill local workflow nodes or call provider adapter | Execution infrastructure, not design reasoning |
| mcp.js | Expose menus, prompt, apply, generate and result operations to an agent | Tool access does not provide the agent's selection judgment |

## Operating flow and implementation

| Stage | Connected mechanism | Returned state |
|---|---|---|
| Select controls | Menu choice, free text or drag updates state | Selected values and drawing |
| Translate controls | Slider values select phrases; server compiles prompt | Preview text and dimensions |
| Choose execution path | References/model may select guide or edit workflow | Prompt, reference list, model and workflow |
| Submit | Fill workflow/provider payload and queue | Job ID plus effective prompt/size/seed |
| Retrieve | Poll provider/local history; fetch images | Images or explicit error |
| Iterate | Restore/edit settings and preview again | New snapshot; old image can be marked stale |

[Slider-to-text path](https://github.com/DashDashDesign/Kara/blob/2f1d86aa40a5ec8ab2263f9846bd019457fdef56/public/app.js#L1514-L1560) maps controls to five phrase bands, stores detailed slider values separately and schedules preview. [Face geometry](https://github.com/DashDashDesign/Kara/blob/2f1d86aa40a5ec8ab2263f9846bd019457fdef56/public/app.js#L2159-L2208) computes schematic outline and eye parameters from controls. [Drag mapping](https://github.com/DashDashDesign/Kara/blob/2f1d86aa40a5ec8ab2263f9846bd019457fdef56/public/app.js#L2617-L2657) maps face handles back to slider axes. This is inspectable parameter coupling, not proof that a generated image matches the same geometry.

[Prompt compiler](https://github.com/DashDashDesign/Kara/blob/2f1d86aa40a5ec8ab2263f9846bd019457fdef56/lib/prompt.js) cleans invalid selections, respects single/multi choices, handles free text and assigns roles to reference images. In sheet-reference mode it preserves the reference person instead of emitting the normal person-menu description. Hair and facial hair are assembled as prompt fragments; a bald option can suppress a hair-color fragment. No automatic face/hair compatibility solver was observed in this compiler.

[Preview and generation](https://github.com/DashDashDesign/Kara/blob/2f1d86aa40a5ec8ab2263f9846bd019457fdef56/server.js#L268-L303) calls the shared prompt-building path for preview, while generation also fits prompt length, chooses a seed, loads a workflow, uploads supported references and queues it. [Guide/edit workflow selection](https://github.com/DashDashDesign/Kara/blob/2f1d86aa40a5ec8ab2263f9846bd019457fdef56/server.js#L139-L161) connects model capability and available references to workflow choice. [Node injection](https://github.com/DashDashDesign/Kara/blob/2f1d86aa40a5ec8ab2263f9846bd019457fdef56/lib/comfy.js#L245-L286) locates positive-text nodes and fills seed/size/guide values before pruning. [Queue and result paths](https://github.com/DashDashDesign/Kara/blob/2f1d86aa40a5ec8ab2263f9846bd019457fdef56/lib/comfy.js#L322-L357) submits the local graph or delegates to a provider adapter; [Local job state](https://github.com/DashDashDesign/Kara/blob/2f1d86aa40a5ec8ab2263f9846bd019457fdef56/lib/comfy.js#L420-L464) interprets output/history/queue status.

[Prompt operation](https://github.com/DashDashDesign/Kara/blob/2f1d86aa40a5ec8ab2263f9846bd019457fdef56/mcp.js#L191-L193) reaches preview without generation. The MCP bridge can also set choices in an open app or generate through the server. [Generation dispatch](https://github.com/DashDashDesign/Kara/blob/2f1d86aa40a5ec8ab2263f9846bd019457fdef56/mcp.js#L371-L389) uses a quote stage for non-local providers and creates a tracked job. Quote timing/provider/model checks are mechanical conditions; understanding and obtaining user approval still belongs to the agent. The HTTP generation route is a separate entry and should not be described as governed by every MCP-specific step.

[History and stale settings](https://github.com/DashDashDesign/Kara/blob/2f1d86aa40a5ec8ab2263f9846bd019457fdef56/public/app.js#L1158-L1196) records snapshots and restores selections/custom text. It distinguishes changed settings from the settings associated with the visible image. This is useful provenance feedback, not recognition measurement.

## Evidence and limits

[Mock setup](https://github.com/DashDashDesign/Kara/blob/2f1d86aa40a5ec8ab2263f9846bd019457fdef56/test/run-tests.js#L66-L85) starts fake ComfyUI and the app. [Graph-injection assertions](https://github.com/DashDashDesign/Kara/blob/2f1d86aa40a5ec8ab2263f9846bd019457fdef56/test/run-tests.js#L280-L301) checks prompt, seed, dimensions and returned job behavior. Reading these definitions establishes intended integration checks; no tests ran here, and mocks cannot establish aesthetic or identity quality.

[Package manifest](https://github.com/DashDashDesign/Kara/blob/2f1d86aa40a5ec8ab2263f9846bd019457fdef56/package.json) defines the server/test commands and Node requirement. [README](https://github.com/DashDashDesign/Kara/blob/2f1d86aa40a5ec8ab2263f9846bd019457fdef56/README.md) describes app/MCP usage. License inspected: [MIT](https://github.com/DashDashDesign/Kara/blob/2f1d86aa40a5ec8ab2263f9846bd019457fdef56/LICENSE). Model catalogs, prices, platform claims, network/privacy guarantees and all provider adapters were not independently verified.

## Impact on appearance-design

Useful ideas are explicit adjustable controls, separate preview/execution actions, preserved reference roles and settings-versus-result provenance. Those could support a later visual workflow. They do not require changing our text-first skill into a menu app.

For current head design, the smaller alternative is concrete relationship descriptions and integrated proposals using existing choices. Exposed face sliders do not replace full-hairstyle knowledge or explain why an agent chose a combination. A tool integration would add model, UI, job and reference dependencies without yet resolving that design gap.
