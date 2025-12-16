---
id: 3
title: update-constitution-ai-subagents
stage: constitution
date: 2025-12-16
surface: agent
model: Claude Sonnet 4.5
feature: none
branch: master
user: Computer World
command: Manual constitution update
labels: [constitution,ai,subagents,skills]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - ".specify/memory/constitution.md"
tests:
 - "No tests run for constitution update"
---

## Prompt

Please read the existing constitution for my Basic Command‑Line Todo Application and update it to support AI sub‑agents and skills.

Keep all current principles, but:

Add a new core principle that allows multiple AI sub‑agents and reusable skills, as long as they follow this constitution and the spec‑driven workflow.

State that each sub‑agent must have a clear, narrow role (for example: writing specs, planning, implementation, testing, or refactoring) and must not bypass the specification or plan.

In the Technical Standards section, add that sub‑agents and skills should read the constitution and specs first, then work only on focused tasks such as generating tests, improving error messages, or refactoring.

In the Governance section, add that every sub‑agent or skill must be documented in the repository (for example in CLAUDE.md or agents-and-skills.md) and they must not introduce features that conflict with the constitution (like persistence or a GUI) unless the constitution is officially updated through the proper amendment process.

## Response snapshot

Updated the constitution to version 1.2.0, adding a new core principle "AI Sub-Agents and Skills Support" that allows multiple AI sub-agents and reusable skills while requiring them to follow the constitution and spec-driven workflow. Added requirements for sub-agents to have clear, narrow roles and not bypass specifications or plans. Updated the Technical Standards section to specify that sub-agents and skills should read the constitution and specs first, working only on focused tasks. Enhanced the Governance section to require documentation of all sub-agents/skills in the repository and prevent them from introducing conflicting features without proper constitution amendments.

## Outcome

- ✅ Impact: Updated constitution file at .specify/memory/constitution.md to version 1.2.0
- 🧪 Tests: No tests run for constitution update
- 📁 Files: 1 file updated (.specify/memory/constitution.md)
- 🔁 Next prompts: Continue development with AI sub-agents following the updated constitution
- 🧠 Reflection: Constitution now properly supports AI sub-agents while maintaining architectural boundaries

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A for constitution update
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Implement sub-agents following the new guidelines