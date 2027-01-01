# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- A `VERSION` file.
- `ui-qa` review pages format notes with headings, bullets and bold, and order each screen before and after, light then dark.

## 2026-12-31

### Added

- `ui-qa` skill: the agent judges its UI work, proposes new screens before building them and shows HTML replicas.
- `learn` skill: `/learn` records what an agent did that you don't want repeated, and `/learn review` turns those records into skill changes.
- `ui-qa` review pages explain the change: optional `notes` and `note` manifest fields.

### Changed

- `ui-elements` keeps warnings, consequences and questions as sentences, and says where errors and warnings go.
- `ui-qa` shows representative screens, tries one before a batch and asks before a long run.
- Define has the user judge looks on the `ui-qa` review page, and Build stops on a step that conflicts with a skill or costs too much.
- **Breaking:** Define no longer checks your understanding of a design before asking you to approve it.
- **Breaking:** `ui-qa` saves replicas under `$HOME/dev/ai-meta/reviews/` instead of `$HOME/dev/reviews/`.
- **Breaking:** Maintain no longer claims to cover retiring software or learning from its use.
- Review fixes what it finds and shows a brief report with no code, with `ui-qa` replicas of any UI.
- Define and Build use `ui-qa` for UI work, and a new screen waits for approval before it is built.

## 2026-12-29

### Added

- `ui-elements` skill for what goes on screen.
- Every project keeps a `CHANGELOG.md` in the Keep a Changelog format, one line per change.

### Changed

- **Breaking:** each work effort is one plan file in `docs/work/plans/`, replacing `design.md` and `plan.md`.
- **Breaking:** health check reports are `docs/work/health-checks/health-check-<date>.md`.
- User and developer guides keep their key sections, and larger ones get their own pages.

## 2026-12-28

### Added

- Optional prototype step in Define, and skipping Plan for one-session changes.

### Changed

- **Breaking:** renamed `docs-project` to `documentation`, `py-unit-tests` to `unit-tests` and `*-projects` to `projects-*`.
- Health checks ask before migrating a project's documentation.
- Agent instructions go in `AGENTS.md`, which `CLAUDE.md` imports.
- Document templates keep their metadata in YAML frontmatter.
- Unit testing rules apply to every language.

### Removed

- PRDs, ADRs, incident records and team processes from the SDLC.

## 2026-12-27

### Added

- Skills for each stage of the agentic SDLC: Define, Plan, Build, Review, Release and Maintain.
- Skills to explore an idea and to health check a repository.
- Convention skills for documentation, git, unit tests, C and Python, and a domain modeling skill.
- README and MIT license.

### Changed

- Shipping work now warns about unreviewed changes, as releasing does.
- Default models are Sonnet 5.6 and Opus 5.6.

### Removed

- The `claude-planning-docs` skill.
