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
        ["valid/repository-v2-apps.toml", "repository-v2", True],
        ["valid/repository-v2-components.toml", "repository-v2", True],
        ["valid/repository-v2-listing.toml", "repository-v2", True],
        ["invalid/repository-v2-app-and-component.toml", "repository-v2", False],
        ["invalid/repository-v2-apps-and-components.toml", "repository-v2", False],
        ["invalid/repository-v2-media-no-url.toml", "repository-v2", False],
        ["invalid/repository-v2-media-type.toml", "repository-v2", False],
        ["invalid/repository-v2-media-extra-key.toml", "repository-v2", False],
    ],
)
def test_schema_validate_file(
    pytester, resources_folder, base_path, schema_name, expected
):
    path = resources_folder / base_path
    pytester.makepyfile(
        f"""
        def test_schema_validate_file(schema_validate_file):
            assert schema_validate_file(path="{path}", schema_name="{schema_name}") is {expected}
        """
    )
    result = pytester.runpytest()
    result.assert_outcomes(passed=1)


@pytest.mark.parametrize(
    "base_path,schema_name,file_type,expected",
    [
        ["valid/github-workflow-changelog.yml", "github-workflow", "yaml", True],
        ["valid/github-workflow-code.yml", "github-workflow", "yaml", True],
        ["valid/github-workflow-lint.yml", "github-workflow", "yaml", True],
        ["valid/package.json", "package", "json", True],
        ["valid/pyproject.toml", "pyproject", "toml", True],
        ["valid/repository-v1.toml", "repository-v1", "toml", True],
        ["valid/repository-v2-simple.toml", "repository-v2", "toml", True],
        ["valid/repository-v2-complete.toml", "repository-v2", "toml", True],
        ["valid/tsconfig.json", "tsconfig", "json", True],
        ["invalid/github-workflow-changelog.yml", "github-workflow", "yaml", False],
        ["invalid/github-workflow-code.yml", "github-workflow", "yaml", False],
        ["invalid/github-workflow-lint.yml", "github-workflow", "yaml", False],
        ["invalid/package.json", "package", "json", False],
        ["invalid/pyproject.toml", "pyproject", "toml", False],
        ["invalid/repository-v1.toml", "repository-v1", "toml", False],
        ["invalid/repository-v2.toml", "repository-v2", "toml", False],
        ["invalid/tsconfig.json", "tsconfig", "json", False],
        ["valid/repository-v2-publishing.toml", "repository-v2", "toml", True],
        ["invalid/repository-v2-publishing-mode.toml", "repository-v2", "toml", False],
        ["invalid/repository-v2-publishing-index.toml", "repository-v2", "toml", False],
        [
            "invalid/repository-v2-publish-and-publishing.toml",
            "repository-v2",
            "toml",
            False,
        ],
        ["valid/repository-v2-apps.toml", "repository-v2", "toml", True],
        ["valid/repository-v2-components.toml", "repository-v2", "toml", True],
        ["valid/repository-v2-listing.toml", "repository-v2", "toml", True],
        [
            "invalid/repository-v2-app-and-component.toml",
            "repository-v2",
            "toml",
            False,
        ],
        [
            "invalid/repository-v2-apps-and-components.toml",
            "repository-v2",
            "toml",
            False,
        ],
        ["invalid/repository-v2-media-no-url.toml", "repository-v2", "toml", False],
        ["invalid/repository-v2-media-type.toml", "repository-v2", "toml", False],
        ["invalid/repository-v2-media-extra-key.toml", "repository-v2", "toml", False],
    ],
)
def test_schema_validate_string(
    pytester, resources_folder, base_path, schema_name, file_type, expected
):
    path = resources_folder / base_path
    pytester.makepyfile(
        f"""
        from pathlib import Path


        def test_schema_validate_string(schema_validate_string):

            data = Path("{path}").read_text()
            assert schema_validate_string(data=data, schema_name="{schema_name}", file_type="{file_type}") is {expected}
        """
    )
    result = pytester.runpytest()
    result.assert_outcomes(passed=1)


@pytest.mark.parametrize(
    "base_path,schema_name,expected",
    [
        ["invalid/github-workflow-changelog.yml", "github-workflow", False],
        ["invalid/github-workflow-code.yml", "github-workflow", False],
        ["invalid/github-workflow-lint.yml", "github-workflow", False],
        ["invalid/package.json", "package", False],
        ["invalid/pyproject.toml", "pyproject", False],
        ["invalid/repository-v1.toml", "repository-v1", False],
        ["invalid/repository-v2.toml", "repository-v2", False],
        ["invalid/tsconfig.json", "tsconfig", False],
        ["valid/github-workflow-changelog.yml", "github-workflow", True],
        ["valid/github-workflow-code.yml", "github-workflow", True],
        ["valid/github-workflow-lint.yml", "github-workflow", True],
        ["valid/package.json", "package", True],
        ["valid/pyproject.toml", "pyproject", True],
        ["valid/repository-v1.toml", "repository-v1", True],
        ["valid/repository-v2-simple.toml", "repository-v2", True],
        ["valid/repository-v2-complete.toml", "repository-v2", True],
        ["valid/tsconfig.json", "tsconfig", True],
        ["valid/repository-v2-publishing.toml", "repository-v2", True],
        ["invalid/repository-v2-publishing-mode.toml", "repository-v2", False],
        ["invalid/repository-v2-publishing-index.toml", "repository-v2", False],
        ["invalid/repository-v2-publish-and-publishing.toml", "repository-v2", False],
        ["valid/repository-v2-apps.toml", "repository-v2", True],
        ["valid/repository-v2-components.toml", "repository-v2", True],
        ["valid/repository-v2-listing.toml", "repository-v2", True],
        ["invalid/repository-v2-app-and-component.toml", "repository-v2", False],
        ["invalid/repository-v2-apps-and-components.toml", "repository-v2", False],
        ["invalid/repository-v2-media-no-url.toml", "repository-v2", False],
        ["invalid/repository-v2-media-type.toml", "repository-v2", False],
        ["invalid/repository-v2-media-extra-key.toml", "repository-v2", False],
    ],
)
def test_schema_validate(pytester, resources_folder, base_path, schema_name, expected):
    path = resources_folder / base_path
    pytester.makepyfile(
        f"""
        from pytest_jsonschema.loaders import data_from_file


        def test_schema_validate(schema_validate):

            data = data_from_file("{path}")
            assert schema_validate(data=data, schema_name="{schema_name}") is {expected}
        """
    )
    result = pytester.runpytest()
    result.assert_outcomes(passed=1)


SUPPORTED_FILE_TYPES = "json, toml, yaml"


@pytest.mark.parametrize(
    "file_type,expected_message",
    [
        [
            "xml",
            f"Unsupported file_type 'xml'; supported values are: {SUPPORTED_FILE_TYPES}",
        ],
        [
            "",
            f"Unsupported file_type ''; supported values are: {SUPPORTED_FILE_TYPES}",
        ],
    ],
)
def test_schema_validate_string_unsupported_file_type(
    pytester, file_type, expected_message
):
    pytester.makepyfile(
        f"""
        import pytest


        def test_schema_validate_string(schema_validate_string):

            with pytest.raises(ValueError) as excinfo:
                schema_validate_string(data="{{}}", schema_name="package", file_type="{file_type}")
            assert str(excinfo.value) == {expected_message!r}
        """
    )
    result = pytester.runpytest()
    result.assert_outcomes(passed=1)


def test_schema_validate_string_without_file_type(pytester):
    pytester.makepyfile(
        f"""
        import pytest


        def test_schema_validate_string(schema_validate_string):

            with pytest.raises(ValueError) as excinfo:
                schema_validate_string(data="{{}}", schema_name="package")
            assert str(excinfo.value) == {f"Unsupported file_type ''; supported values are: {SUPPORTED_FILE_TYPES}"!r}
        """
    )
    result = pytester.runpytest()
    result.assert_outcomes(passed=1)


def test_schema_validate_file_unsupported_extension(pytester):
    pytester.makefile(".txt", data='{"name": "pytest-jsonschema"}')
    pytester.makepyfile(
        f"""
        import pytest


        def test_schema_validate_file(schema_validate_file):

            with pytest.raises(ValueError) as excinfo:
                schema_validate_file(path="data.txt", schema_name="package")
            assert str(excinfo.value) == {f"Unsupported file_type ''; supported values are: {SUPPORTED_FILE_TYPES}"!r}
        """
    )
    result = pytester.runpytest()
    result.assert_outcomes(passed=1)
