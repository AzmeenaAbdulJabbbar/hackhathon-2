---
description: "Task list for CLI Todo Application implementation"
---

# Tasks: CLI Todo Application

**Input**: Design documents from `/specs/1-cli-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The feature specification requests comprehensive test coverage for all acceptance scenarios, validation rules, and edge cases.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths follow the structure defined in plan.md: `src/todo_app/`

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure: src/todo_app/, tests/, pyproject.toml
- [x] T002 Initialize Python 3.13+ project with UV dependencies in pyproject.toml
- [x] T003 [P] Configure linting and formatting tools (Black, flake8)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T004 Create Task data model in src/todo_app/models/task.py
- [x] T005 [P] Create InMemoryTaskStore in src/todo_app/core/store.py
- [x] T006 [P] Create validation framework in src/todo_app/core/validator.py
- [x] T007 Create custom exception classes in src/todo_app/core/exceptions.py
- [x] T008 Setup CLI argument parsing infrastructure in src/todo_app/cli/main.py
- [x] T009 Create output formatting utilities in src/todo_app/utils/formatter.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add Tasks (Priority: P1) 🎯 MVP

**Goal**: Enable users to add tasks with title and description to their todo list

**Independent Test**: Can add tasks via CLI commands and verify they appear in the system, delivering the core value of task tracking.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T010 [P] [US1] Unit test for Task model validation in tests/test_models.py
- [ ] T011 [P] [US1] Unit test for InMemoryTaskStore.add_task method in tests/test_store.py
- [ ] T012 [P] [US1] Integration test for add command functionality in tests/test_commands.py
- [ ] T013 [P] [US1] Test validation of empty title in tests/test_validator.py

### Implementation for User Story 1

- [ ] T014 [P] [US1] Implement Task dataclass with id, title, description, is_completed in src/todo_app/models/task.py
- [ ] T015 [US1] Implement InMemoryTaskStore.add_task method with validation in src/todo_app/core/store.py
- [ ] T016 [US1] Implement title validation (non-empty after stripping) in src/todo_app/core/validator.py
- [ ] T017 [US1] Create AddCommand class in src/todo_app/cli/commands.py
- [ ] T018 [US1] Add 'add' command to CLI argument parser in src/todo_app/cli/main.py
- [ ] T019 [US1] Implement error handling for add command in src/todo_app/cli/commands.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - List Tasks with Status (Priority: P1)

**Goal**: Enable users to view all their tasks with current status indicators

**Independent Test**: Can add tasks and then list them to verify they display correctly with status indicators, delivering visibility into task management.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [ ] T020 [P] [US2] Unit test for InMemoryTaskStore.list_tasks method in tests/test_store.py
- [ ] T021 [P] [US2] Unit test for task list formatting in tests/test_formatter.py
- [ ] T022 [P] [US2] Integration test for list command functionality in tests/test_commands.py
- [ ] T023 [P] [US2] Test empty list scenario in tests/test_commands.py

### Implementation for User Story 2

- [ ] T024 [US2] Implement InMemoryTaskStore.list_tasks method in src/todo_app/core/store.py
- [ ] T025 [US2] Implement task list formatting with status indicators in src/todo_app/utils/formatter.py
- [ ] T026 [US2] Create ListCommand class in src/todo_app/cli/commands.py
- [ ] T027 [US2] Add 'list' command to CLI argument parser in src/todo_app/cli/main.py
- [ ] T028 [US2] Implement status indicators (✓ for complete, ○ for incomplete) in src/todo_app/utils/formatter.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Mark Tasks Complete/Incomplete (Priority: P2)

**Goal**: Enable users to mark tasks as complete or incomplete to track progress

**Independent Test**: Can mark tasks as complete/incomplete and verify the status updates, delivering the task lifecycle functionality.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [ ] T029 [P] [US3] Unit test for InMemoryTaskStore.complete_task method in tests/test_store.py
- [ ] T030 [P] [US3] Unit test for InMemoryTaskStore.incomplete_task method in tests/test_store.py
- [ ] T031 [P] [US3] Integration test for complete command functionality in tests/test_commands.py
- [ ] T032 [P] [US3] Integration test for incomplete command functionality in tests/test_commands.py

### Implementation for User Story 3

- [ ] T033 [US3] Implement InMemoryTaskStore.complete_task method in src/todo_app/core/store.py
- [ ] T034 [US3] Implement InMemoryTaskStore.incomplete_task method in src/todo_app/core/store.py
- [ ] T035 [US3] Create CompleteCommand class in src/todo_app/cli/commands.py
- [ ] T036 [US3] Create IncompleteCommand class in src/todo_app/cli/commands.py
- [ ] T037 [US3] Add 'complete' and 'incomplete' commands to CLI argument parser in src/todo_app/cli/main.py

**Checkpoint**: At this point, User Stories 1, 2 AND 3 should all work independently

---

## Phase 6: User Story 4 - Update Task Details (Priority: P3)

**Goal**: Enable users to update task details (title and description) to keep tasks accurate

**Independent Test**: Can update task details and verify the changes persist, delivering task modification capability.

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [ ] T038 [P] [US4] Unit test for InMemoryTaskStore.update_task method in tests/test_store.py
- [ ] T039 [P] [US4] Integration test for update command functionality in tests/test_commands.py
- [ ] T040 [P] [US4] Test validation for empty title during update in tests/test_validator.py

### Implementation for User Story 4

- [ ] T041 [US4] Implement InMemoryTaskStore.update_task method in src/todo_app/core/store.py
- [ ] T042 [US4] Create UpdateCommand class in src/todo_app/cli/commands.py
- [ ] T043 [US4] Add 'update' command to CLI argument parser in src/todo_app/cli/main.py
- [ ] T044 [US4] Implement validation for update command in src/todo_app/cli/commands.py

**Checkpoint**: At this point, User Stories 1, 2, 3 AND 4 should all work independently

---

## Phase 7: User Story 5 - Delete Tasks by ID (Priority: P3)

**Goal**: Enable users to delete tasks by ID to remove tasks they no longer need

**Independent Test**: Can delete tasks and verify they are removed from the list, delivering task removal functionality.

### Tests for User Story 5 (OPTIONAL - only if tests requested) ⚠️

- [ ] T045 [P] [US5] Unit test for InMemoryTaskStore.delete_task method in tests/test_store.py
- [ ] T046 [P] [US5] Integration test for delete command functionality in tests/test_commands.py
- [ ] T047 [P] [US5] Test behavior when deleting middle task (ID retention) in tests/test_store.py

### Implementation for User Story 5

- [ ] T048 [US5] Implement InMemoryTaskStore.delete_task method in src/todo_app/core/store.py
- [ ] T049 [US5] Create DeleteCommand class in src/todo_app/cli/commands.py
- [ ] T050 [US5] Add 'delete' command to CLI argument parser in src/todo_app/cli/main.py
- [ ] T051 [US5] Ensure other tasks retain their IDs after deletion in src/todo_app/core/store.py

**Checkpoint**: At this point, User Stories 1, 2, 3, 4 AND 5 should all work independently

---

## Phase 8: User Story 6 - CLI Help and Usage Information (Priority: P2)

**Goal**: Provide users with help information about available commands

**Independent Test**: Can run help commands and verify helpful usage information is displayed, delivering user guidance capability.

### Tests for User Story 6 (OPTIONAL - only if tests requested) ⚠️

- [ ] T052 [P] [US6] Test --help flag functionality in tests/test_cli.py
- [ ] T053 [P] [US6] Test -h flag functionality in tests/test_cli.py
- [ ] T054 [P] [US6] Test help for individual commands in tests/test_cli.py

### Implementation for User Story 6

- [ ] T055 [US6] Configure argparse with proper help text for all commands in src/todo_app/cli/main.py
- [ ] T056 [US6] Ensure help displays when no arguments provided in src/todo_app/cli/main.py
- [ ] T057 [US6] Implement consistent help formatting using CLI-UX pattern skill

**Checkpoint**: All user stories should now be independently functional

---

## Phase 9: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T058 [P] Add type hints to all functions in all modules
- [ ] T059 [P] Add docstrings to all public functions in all modules
- [ ] T060 [P] Implement consistent error message formatting using Error Handling Pattern Skill
- [ ] T061 [P] Add comprehensive error handling for all edge cases from spec
- [ ] T062 [P] Run full test suite and ensure all tests pass
- [ ] T063 [P] Performance test to verify add/list operations meet time requirements
- [ ] T064 [P] Test all acceptance scenarios from specification
- [x] T065 Update README.md with setup and usage instructions

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 4 (P3)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 5 (P3)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 6 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Unit test for Task model validation in tests/test_models.py"
Task: "Unit test for InMemoryTaskStore.add_task method in tests/test_store.py"

# Launch all models for User Story 1 together:
Task: "Implement Task dataclass with id, title, description, is_completed in src/todo_app/models/task.py"
Task: "Implement InMemoryTaskStore.add_task method with validation in src/todo_app/core/store.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
- Sub-Agent Recommendations: Implementation agents for core logic, Test agents for test creation, CLI-UX Pattern Skill for consistent command structure, Validation Framework Skill for input validation, Error Handling Pattern Skill for consistent error messages