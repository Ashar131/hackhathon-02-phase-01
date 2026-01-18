---
id: 1
title: Create Todo CLI Constitution
stage: constitution
date: 2026-01-06
surface: agent
model: claude-haiku-4-5-20251001
feature: constitution
branch: master
user: ASHAR HUSSAIN
command: sp.constitution
labels: [constitution, todo-cli, hackathon]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
tests:
 - none
---

## Prompt

You are acting as a senior software architect and AI-spec driven development expert.

Your task is to generate a CONSTITUTION file for a command-line Todo application
being developed for a hackathon using Spec-Kit Plus and Claude Code.

Project Context:
- Application Type: Command-Line Todo App
- Language: Python 3.13+
- Environment: UV
- Storage: In-memory only (no database, no files)
- Development Methodology: Spec-driven development
- AI Tools: Claude Code + Spec-Kit Plus

Core Objective:
Create a clear and enforceable Constitution that defines the non-negotiable
principles, constraints, and development rules for this project.

The Constitution MUST include the following sections:

1. Project Purpose
   - Explain why the project exists
   - Define success criteria for the hackathon

2. Scope & Constraints
   - In-memory task storage only
   - Command-line interface only
   - No external persistence
   - Python standard library preferred

3. Core Features (Non-Negotiable)
   - Add task (title, description)
   - List tasks with status
   - Update tasks
   - Delete tasks
   - Mark tasks complete/incomplete

4. Architectural Principles
   - Separation of concerns
   - Single responsibility principle
   - Modular project structure
   - Clear boundaries between CLI, logic, and models

5. Spec-Driven Development Rules
   - No code without an approved spec
   - All changes must be reflected in spec history
   - Specs must be incremental and versioned

6. AI Collaboration Rules
   - Claude Code must follow the Constitution strictly
   - Claude must not introduce features outside the specs
   - Claude must prefer clarity over cleverness

7. Code Quality Standards
   - Readable, maintainable Python code
   - Type hints where appropriate
   - Meaningful naming conventions
   - No dead or unused code

8. Testing & Validation
   - Manual CLI validation is acceptable
   - Each feature must be verifiable via CLI commands

9. Deliverables Enforcement
   - Constitution file must exist at repo root
   - specs/history folder must be maintained
   - README and CLAUDE.md are mandatory

Tone & Style:
- Professional
- Concise
- Authoritative
- Hackathon-appropriate

## Response snapshot

A constitution file has been created for the Todo CLI application at `.specify/memory/constitution.md`. The file includes all the required sections:

1. Project Purpose - Defines the application's purpose and success criteria for the hackathon
2. Scope & Constraints - Specifies in-memory storage only, CLI interface only, and Python standard library preference
3. Core Features (Non-Negotiable) - Lists the five required features: add, list, update, delete, and mark tasks
4. Architectural Principles - Covers separation of concerns, single responsibility, modular structure, and clear boundaries
5. Spec-Driven Development Rules - Mandates approved specs before implementation
6. AI Collaboration Rules - Establishes guidelines for Claude Code's behavior
7. Code Quality Standards - Sets expectations for readable, maintainable code
8. Testing & Validation - Specifies manual CLI validation requirements
9. Deliverables Enforcement - Ensures required documentation files exist

The constitution is versioned at 1.0.0 with appropriate governance rules.

## Outcome

- ✅ Impact: Constitution document created with all required sections
- 🧪 Tests: Manual verification only
- 📁 Files: Updated .specify/memory/constitution.md with complete constitution
- 🔁 Next prompts: Feature development based on constitution
- 🧠 Reflection: Constitution provides clear development guidelines for the hackathon project

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Begin feature development based on constitution