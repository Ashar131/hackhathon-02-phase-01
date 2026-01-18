<!--
Sync Impact Report:
- Version change: N/A → 1.0.0 (initial constitution)
- Added sections: All principles and governance sections
- Templates requiring updates: N/A (new project)
- Follow-up TODOs: None
-->

# Todo CLI Constitution

## Project Purpose
The Todo CLI application exists to provide a simple, efficient command-line interface for managing personal tasks and toplevel items during hackathon development. Success is defined by implementing all core features within the hackathon timeframe with clean, maintainable code that follows spec-driven development principles.

## Core Principles

### Scope & Constraints
The application MUST operate with in-memory task storage only, with no external persistence to files or databases. The application MUST be a command-line interface only, with no GUI components. Implementation MUST prefer Python standard library modules over external dependencies, using UV as the package manager.

### Core Features (Non-Negotiable)
The application MUST implement these five core features: (1) Add task with title and description, (2) List tasks with status indicators, (3) Update existing tasks, (4) Delete tasks, and (5) Mark tasks as complete/incomplete. These features form the minimal viable product for hackathon success.

### Architectural Principles
The codebase MUST follow separation of concerns with clear boundaries between CLI interface, business logic, and data models. Each module and class MUST follow the single responsibility principle. The project structure MUST be modular with distinct components for CLI handling, task management, and data models to ensure maintainability and testability.

### Spec-Driven Development Rules
No code implementation is permitted without an approved spec document. All changes to functionality MUST be reflected in spec history before implementation. Specs MUST be incremental and versioned, with each feature tracked through its own spec document to maintain clear development history.

### AI Collaboration Rules
Claude Code MUST follow this Constitution strictly without deviation. Claude MUST NOT introduce features or functionality outside the approved specifications. Claude MUST prefer clarity and readability over clever or complex implementations, ensuring code remains maintainable and understandable.

### Code Quality Standards
All Python code MUST be readable and maintainable with appropriate type hints where beneficial for clarity. Naming conventions MUST be meaningful and consistent across the codebase. The codebase MUST NOT contain dead or unused code, with all functions and classes serving a clear purpose in the application's functionality.

## Testing & Validation
Manual CLI validation is acceptable for the hackathon timeline. Each feature MUST be verifiable via CLI commands to ensure proper functionality. Automated testing is encouraged where time permits, but manual verification through CLI commands is the minimum requirement for feature validation.

## Deliverables Enforcement
The Constitution file MUST exist at the repository root to establish development guidelines. The specs/history folder MUST be maintained to track feature development and changes. README.md and CLAUDE.md files are mandatory documentation that must be present and up-to-date.

## Governance

This Constitution establishes the non-negotiable principles and constraints for the Todo CLI project. All development activities MUST comply with these principles. Amendments to this Constitution require explicit approval and must be documented with clear justification for the change. The development team is responsible for ensuring all code submissions align with these principles.

**Version**: 1.0.0 | **Ratified**: 2026-01-06 | **Last Amended**: 2026-01-06
