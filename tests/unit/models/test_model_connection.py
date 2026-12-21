# tests\unit\models\test_model_connection.py

import pytest

from hanneia_core.models import ModelClient, get_model


@pytest.mark.anyio
async def test_model_connection() -> None:
    client = ModelClient(get_model())

    try:
        models = await client.list_models()

        assert any(model["id"] == "CianiQwen" for model in models["data"])

    finally:
        await client.close()
