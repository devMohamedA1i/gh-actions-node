"""Reusable GitHub Actions workflow templates for Node."""
# ruff: noqa: E501

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import yaml

WORKFLOWS = {
    "node-ci": """name: Node CI\non:\n  workflow_call:\n    inputs:\n      node-version:\n        type: str\n        default: "22"\njobs:\n  test:\n    runs-on: ubuntu-latest\n    steps:\n      - uses: actions/checkout@v4\n      - uses: pnpm/action-setup@v4\n      - uses: actions/setup-node@v4\n        with:\n          node-version: ${{ inputs.node-version }}\n          cache: pnpm\n      - run: pnpm install --frozen-lockfile\n      - run: pnpm lint\n      - run: pnpm test\n      - run: pnpm exec playwright test\n      - run: pnpm build\n""",
    "node-container": """name: Node Container\non:\n  workflow_call:\n    inputs:\n      image:\n        type: str\n        required: true\njobs:\n  publish:\n    runs-on: ubuntu-latest\n    steps:\n      - uses: actions/checkout@v4\n      - uses: docker/setup-qemu-action@v3\n      - uses: docker/setup-buildx-action@v3\n      - uses: docker/login-action@v3\n      - uses: docker/build-push-action@v6\n        with:\n          platforms: linux/amd64,linux/arm64\n          tags: ${{ inputs.image }}:latest\n""",
}


@dataclass(frozen=True, slots=True)
class Finding:
    rule: str
    message: str

    def to_dict(self):
        return {"rule": self.rule, "message": self.message}


def list_workflows():
    return sorted(WORKFLOWS)


def render(name):
    try:
        return WORKFLOWS[name]
    except KeyError:
        raise ValueError(f"unknown workflow: {name}") from None


def validate_workflow(text):
    findings = []
    try:
        data = yaml.safe_load(text) or {}
    except yaml.YAMLError as exc:
        return [Finding("invalid_yaml", str(exc))]
    trigger = data.get(True) or data.get("on") or {}
    if "workflow_call" not in trigger:
        findings.append(
            Finding("missing_workflow_call", "reusable workflow must trigger on workflow_call")
        )
    if not (data.get("jobs") or {}):
        findings.append(Finding("missing_jobs", "workflow must define jobs"))
    joined = str(data)
    if "actions/checkout" not in joined:
        findings.append(Finding("missing_checkout", "workflow should check out the repository"))
    if "pnpm" in joined and "cache: pnpm" not in text and 'cache: "pnpm"' not in text:
        findings.append(Finding("missing_pnpm_cache", "setup-node should cache pnpm"))
    return findings


def validate_file(path):
    return validate_workflow(Path(path).read_text(encoding="utf-8"))
