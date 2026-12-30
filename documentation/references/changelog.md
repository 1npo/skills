# Changelog

`CHANGELOG.md` in the repository root records every change worth knowing about, for the people who use or maintain the project. It follows [Keep a Changelog 1.1.0](https://keepachangelog.com/en/1.1.0/).

In a repository owned by others, follow its conventions, and don't add a changelog unasked.

## Format

```markdown
# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- Export reports as CSV with `--csv`.

## [1.2.0] - 2026-11-06

### Fixed

- A missing config file no longer crashes the first run.

[unreleased]: https://github.com/<owner>/<repo>/compare/v1.2.0...HEAD
[1.2.0]: https://github.com/<owner>/<repo>/compare/v1.1.0...v1.2.0
```

## Rules

- **One line per change.** One bullet on one line, with no sub-bullets or paragraphs. Detail belongs in the docs.
- **Write for a reader, not from the commit message.** Say what is different for them.
- **Group each version's lines by type,** in this order, leaving out empty groups:

  | Heading | For |
  |---|---|
  | `Added` | New features |
  | `Changed` | Changes in existing functionality |
  | `Deprecated` | Features that will be removed |
  | `Removed` | Features now removed |
  | `Fixed` | Bug fixes |
  | `Security` | Vulnerabilities |

- **Always list breaking changes, deprecations and removals,** and say when a change is breaking.
- Leave out what no reader would notice, such as refactors, formatting, tests and typos.
- Newest version first, each with its release date as `YYYY-MM-DD`.
- Mark a release that was pulled: `## [1.1.1] - 2026-11-02 [YANKED]`.
- Claim Semantic Versioning only if the project follows it.
- Add the links at the bottom only for tags that exist on a host that can compare them.

## Keeping it current

- Add the line under `[Unreleased]` in the same change.
- When a change alters or undoes something unreleased, edit that line instead of adding another.
- On release, move the `[Unreleased]` lines under `## [X.Y.Z] - <date>`, leave an empty `[Unreleased]` above it and update the links, in the version bump commit.
- A project with no versions keeps everything under `[Unreleased]`.

## Creating one from git history

An existing project without a changelog gets one as part of the next change to it.

1. Read the whole history, including commit bodies and tags:

   ```sh
   git log --reverse --date=short
   git tag --sort=creatordate
   ```

2. Find the releases from the tags or, without tags, from the commits that changed the version. Date each from its tag or commit. Later commits go under `[Unreleased]`.
3. Under each, write what changed for a reader. Combine related commits, and leave out noise and anything added and then removed before the release. Don't paste commit subjects.
4. Where a commit's effect isn't clear, read its diff. Never guess.
