---
id: 4
title: create-cli-todo-spec
stage: spec
date: 2025-12-16
surface: agent
model: Claude Sonnet 4.5
feature: cli-todo-app
branch: 1-cli-todo-app
user: Computer World
command: /sp.specify
labels: [spec,cli,todo,requirements]
links:
  spec: specs/1-cli-todo-app/spec.md
  ticket: null
  adr: null
  pr: null
files:
 - "specs/1-cli-todo-app/spec.md"
 - "specs/1-cli-todo-app/checklists/requirements.md"
tests:
 - "No tests run for spec creation"
---

## Prompt

```text
Read the current constitution for my Basic Command‑Line Todo Application and create a concise functional spec. The spec must stay within the constitution (Python 3.13+, UV, CLI‑only, in‑memory tasks, clean code, tests). The app must let a user add tasks (title + description), list tasks with status, update tasks, delete by ID, and mark tasks complete/incomplete.

Design the spec so it can be implemented by multiple AI sub‑agents and reusable Skills:

Assume different sub‑agents handle specs, planning, coding, and testing.

Call out places where reusable Skills (for example 'CLI‑UX pattern', 'test‑writer pattern') would be helpful.

Focus on what the system must do: user stories, inputs/outputs, validation rules, edge cases, and clear acceptance criteria for each feature.
```

## Response snapshot

Created a comprehensive functional specification for the CLI Todo Application that includes all required functionality: add tasks, list tasks with status, update tasks, delete by ID, and mark tasks complete/incomplete. The spec includes 6 prioritized user stories (P1-P3), detailed acceptance scenarios, edge cases, functional requirements, validation rules, key entities, and success criteria. The specification is designed to support multiple AI sub-agents and reusable skills with specific recommendations for CLI-UX pattern, test-writer pattern, validation framework, and error handling pattern skills.

## Outcome

- ✅ Impact: Created complete functional spec at specs/1-cli-todo-app/spec.md
- 🧪 Tests: No tests run for spec creation
- 📁 Files: 2 files created (spec.md, requirements.md)
- 🔁 Next prompts: Proceed to /sp.plan for architectural planning
- 🧠 Reflection: Spec fully aligns with constitution and supports sub-agent implementation

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A for spec creation
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Begin architectural planning with /sp.plan