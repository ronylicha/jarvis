import asyncio

from jarvis_core import main
from jarvis_core.llm_router import PROVIDERS


def test_refresh_models_without_provider_covers_all_providers(monkeypatch):
    seen = []

    async def fake_fetch(provider):
        seen.append(provider)
        return [{"id": f"{provider}-model"}]

    monkeypatch.setattr(main.router, "fetch_provider_models", fake_fetch)

    result = asyncio.run(main.refresh_models())

    assert seen == list(PROVIDERS)
    assert list(result["providers"]) == list(PROVIDERS)
    assert result["providers"]["anthropic"]["status"] == "ok"
    assert result["providers"]["anthropic"]["models"] == [{"id": "anthropic-model"}]
