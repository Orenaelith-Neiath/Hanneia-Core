# src\hanneia_core\models\client.py

from typing import TypedDict

import httpx

from hanneia_core.models.manager import ModelConfig


class ModelInfo(TypedDict):
    id: str


class ModelListResponse(TypedDict):
    data: list[ModelInfo]


class ModelClient:
    """HTTP client for an inference model."""

    def __init__(self, model: ModelConfig) -> None:
        self.model = model
        self._client = httpx.AsyncClient(
            base_url=model.url,
            timeout=120.0,
        )

    async def list_models(self) -> ModelListResponse:
        """Retrieve the models available on the inference server."""

        response = await self._client.get("/models")
        response.raise_for_status()

        return response.json()

    async def generate(self, prompt: str) -> str:
        """Generate a text response from the inference model."""

        payload = {
            "model": self.model.model_id,
            "messages": [
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
            "temperature": 0.7,
            "max_tokens": 512,
        }

        response = await self._client.post(
            "/chat/completions",
            json=payload,
        )
        response.raise_for_status()

        data = response.json()

        return data["choices"][0]["message"]["content"]

    async def close(self) -> None:
        """Close the HTTP client."""

        await self._client.aclose()
