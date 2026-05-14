from mate_engine_yourname import YourEngine


def test_plugin_name():
    assert YourEngine.name == "yourname"


def test_manifest():
    assert YourEngine.manifest.api_version == 1


def test_supported_runtimes():
    assert len(YourEngine.supported_runtimes) > 0


# Integration tests — require the backend to be running
# Run with: uv run pytest -m integration

# import pytest
#
# @pytest.mark.integration
# def test_is_available():
#     assert YourEngine().is_available()
#
# @pytest.mark.integration
# def test_list_models():
#     models = YourEngine().list_models()
#     assert isinstance(models, list)
#     assert all("name" in m for m in models)
#
# @pytest.mark.integration
# def test_generate():
#     result = YourEngine().generate("your-model", "Hello!")
#     assert result.tokens_per_second > 0
