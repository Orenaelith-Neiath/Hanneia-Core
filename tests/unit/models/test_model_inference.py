# tests\unit\models\test_model_inference.py

import pytest

from hanneia_core.models import ModelClient, get_model


@pytest.mark.anyio
async def test_model_inference() -> None:
    client = ModelClient(get_model())

    try:
        result = await client.generate(
            "Responde brevemente: ¿Qué es Hanneia?"
        )

        assert isinstance(result, str)
        assert len(result.strip()) > 0

        print(f"\nRespuesta de CianiQwen:\n{result}")

    finally:
        await client.close()