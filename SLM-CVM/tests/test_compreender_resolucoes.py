from types import SimpleNamespace

from src.compreender_resolucoes import _modelo


class OllamaClientStub:
    def __init__(self, names: list[str]):
        self.names = names

    def list(self):
        return [SimpleNamespace(name=name) for name in self.names]


def test_modelo_escolhido_explicitamente():
    cliente = OllamaClientStub(["qwen2.5:3b", "qwen2.5-coder:7b"])

    assert _modelo(cliente, "http://ollama", "qwen2.5:3b") == "qwen2.5:3b"


def test_modelo_padrao_reusa_qualquer_qwen_7b_instalado():
    cliente = OllamaClientStub(["qwen2.5:7b"])

    assert _modelo(cliente, "http://ollama") == "qwen2.5:7b"
