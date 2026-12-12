# infra-gh-actions-node

Reusable GitHub Actions workflows for pnpm caching, ESLint, Vitest, Playwright, and multi-arch Docker builds.

Built in Python for DevOps, application security, and backend infrastructure—container-ready, auditable, and tested offline.

## Problem

Node CI drifts between repos: package managers, caches, and browser installs differ. This template standardises pnpm setup and the lint/test/build sequence.

## Quickstart

1. Install:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
```

2. Render Node CI:

```bash
infra-gh-actions-node render node-ci --output .github/workflows/node-ci.yml
```

3. Validate it:

```bash
infra-gh-actions-node validate .github/workflows/node-ci.yml --fail-on-findings
```

## Architecture

The reusable workflow installs pnpm, sets up Node with pnpm cache, runs frozen-lockfile install, lint, unit tests, Playwright, and build. A container workflow publishes multi-arch images with buildx/QEMU.

## Usage

```yaml
jobs:
  node:
    uses: owner/infra-gh-actions-node/.github/workflows/node-ci.yml@main
```

CLI commands: `list`, `render {node-ci,node-container} [--output PATH]`, and `validate PATH [--json] [--fail-on-findings]`.

## License

Apache-2.0. See [LICENSE](LICENSE).
