<!--
Sync Impact Report:
Version change: 1.1.0 → 1.2.0 (added AI sub-agents and skills support)
Added sections: New core principle for AI sub-agents, Technical Standards for sub-agents, Governance requirements for documentation
Removed sections: None
Templates requiring updates: N/A
Follow-up TODOs: None
-->
# Evolution Todo CLI Application Constitution

## Core Principles

### Clean Code Architecture
All code must follow clean code principles: small functions with single responsibility, clear and descriptive names, minimal side effects, and separation of concerns. The CLI interface must be separated from core task management logic.

### CLI-First Interface
The application provides a command-line interface only. All user interactions follow the text in/out protocol: commands via arguments → output to stdout, errors to stderr. Support both human-readable and structured JSON output formats where appropriate.

### Type Safety and Documentation (NON-NEGOTIABLE)
All functions must include type hints and basic docstrings for public interfaces. This ensures code clarity, maintainability, and enables static analysis tools to catch errors early in the development process.

### Memory-Only Persistence
Tasks are stored in memory only for the duration of the application process. No database or file persistence is implemented. State is lost when the process exits. This keeps the implementation simple and focused on core functionality.

### Test-First Development
Core functionality must be covered by automated tests before implementation. TDD approach: tests written → test cases validated → tests fail → implement functionality → make tests pass. All tests must pass before merging changes.

### Simple Data Structures
Use well-defined data structures (dataclasses) for tasks with clear fields: id, title, description, is_completed. Avoid complex nested structures or unnecessary attributes that complicate the core functionality.

### AI Sub-Agents and Skills Support
The project supports multiple AI sub-agents and reusable skills as long as they follow this constitution and the spec-driven workflow. Each sub-agent must have a clear, narrow role (for example: writing specs, planning, implementation, testing, or refactoring) and must not bypass the specification or plan. Sub-agents and skills must operate within the defined architectural boundaries and not introduce features that conflict with the core principles.

## Technology Stack and Standards
Built with Python 3.13+ using UV for dependency and environment management. Git for version control. Follow PEP 8 style guidelines with Black formatting. Use f-strings for string formatting and avoid complex inheritance hierarchies. The working console app must demonstrate: adding tasks, listing tasks with status indicators, updating task details, deleting tasks by ID, and marking tasks complete/incomplete.

Sub-agents and skills should read the constitution and specs first, then work only on focused tasks such as generating tests, improving error messages, or refactoring. They must not modify core architecture decisions or bypass established workflows.

## Spec-Driven Development Workflow
All development follows Spec-Kit Plus workflow: /sp.specify → /sp.plan → /sp.tasks → /sp.implement → /sp.clarify when needed. Specifications must clearly describe user stories for the 5 basic features: adding tasks, listing tasks with status indicators, updating details, deleting by ID, and toggling completion. Changes to requirements require explicit spec/plan updates, not ad-hoc coding.

## Governance
All code changes must align with this constitution. PRs must verify compliance with all principles. Code reviews check for adherence to clean code, typing, and testing requirements. Use this constitution as the guiding document for all technical decisions. The repository must contain: constitution file, specs history folder, /src directory, README.md with UV setup and run instructions, and CLAUDE.md with Claude Code usage information.

Every sub-agent or skill must be documented in the repository (for example in CLAUDE.md or agents-and-skills.md) and they must not introduce features that conflict with the constitution (like persistence or a GUI) unless the constitution is officially updated through the proper amendment process.

**Version**: 1.2.0 | **Ratified**: 2025-12-16 | **Last Amended**: 2025-12-16