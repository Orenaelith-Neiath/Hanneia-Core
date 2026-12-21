# src\hanneia_core\models\manager.py

from dataclasses import dataclass

from hanneia_core.server.settings.config import get_settings


@dataclass(frozen=True, slots=True)
class ModelConfig:
    """Configuration for an inference model."""

    name: str
    url: str
    model_id: str


class ModelManager:
    """Register and manage available inference models."""

    def __init__(self) -> None:
        settings = get_settings()

        self._models: dict[str, ModelConfig] = {
            "default": ModelConfig(
                name="default",
                url=settings.model_url,
                model_id="CianiQwen",
            )
        }

    def get_model(self, name: str = "default") -> ModelConfig:
        """Return a registered model configuration."""

        try:
            return self._models[name]
        except KeyError:
            raise ValueError(f"Model '{name}' is not registered.") from None


_manager = ModelManager()


def get_model(name: str = "default") -> ModelConfig:
    """Return a registered model configuration."""

    return _manager.get_model(name)
