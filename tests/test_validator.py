from pytest_jsonschema import validator

import pytest


@pytest.mark.parametrize(
    "base_path,schema_name,expected",
    [
        ["valid/github-workflow-changelog.yml", "github-workflow", True],
        ["valid/github-workflow-code.yml", "github-workflow", True],
        ["valid/github-workflow-lint.yml", "github-workflow", True],
        ["valid/package.json", "package", True],
        ["valid/pyproject.toml", "pyproject", True],
        ["valid/repository-v1.toml", "repository-v1", True],
        ["valid/repository-v2-simple.toml", "repository-v2", True],
        ["valid/repository-v2-complete.toml", "repository-v2", True],
        ["valid/tsconfig.json", "tsconfig", True],
        ["invalid/github-workflow-changelog.yml", "github-workflow", False],
        ["invalid/github-workflow-code.yml", "github-workflow", False],
        ["invalid/github-workflow-lint.yml", "github-workflow", False],
        ["invalid/package.json", "package", False],
        ["invalid/pyproject.toml", "pyproject", False],
        ["invalid/repository-v1.toml", "repository-v1", False],
        ["invalid/repository-v2.toml", "repository-v2", False],
        ["invalid/tsconfig.json", "tsconfig", False],
        ["valid/repository-v2-publishing.toml", "repository-v2", True],
        ["invalid/repository-v2-publishing-mode.toml", "repository-v2", False],
        ["invalid/repository-v2-publishing-index.toml", "repository-v2", False],
        ["invalid/repository-v2-publish-and-publishing.toml", "repository-v2", False],
    ],
)
def test_validate(
    resources_folder, load_data, load_schema, base_path, schema_name, expected
):
    func = validator.validate
    data = load_data(resources_folder / base_path)
    schema = load_schema(schema_name)
    assert func(data, schema) is expected
