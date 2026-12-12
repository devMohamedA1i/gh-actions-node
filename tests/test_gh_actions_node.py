from infra_gh_actions_node import list_workflows, render, validate_workflow
from infra_gh_actions_node.cli import main


def test_templates_valid():
    assert list_workflows() == ["node-ci", "node-container"]
    for name in list_workflows():
        assert validate_workflow(render(name)) == []


def test_node_ci_contents():
    text = render("node-ci")
    assert "pnpm/action-setup" in text
    assert "playwright test" in text
    assert "cache: pnpm" in text


def test_cli_render_validate(tmp_path, capsys):
    out = tmp_path / "node.yml"
    assert main(["render", "node-ci", "--output", str(out)]) == 0
    assert main(["validate", str(out), "--fail-on-findings"]) == 0
