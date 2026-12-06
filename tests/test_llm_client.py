
from types import SimpleNamespace

import pytest

from app.llm_client import classify_request, get_generation_settings


def test_rejeita_entrada_vazia():
    with pytest.raises(
        ValueError,
        match="A solicitação não pode estar vazia.",
    ):
        classify_request("   ")


def test_rejeita_resposta_vazia(monkeypatch):
    resposta_simulada = SimpleNamespace(
        choices=[
            SimpleNamespace(
                message=SimpleNamespace(content="   ")
            )
        ]
    )

    cliente_simulado = SimpleNamespace(
        chat=SimpleNamespace(
            completions=SimpleNamespace(
                create=lambda **kwargs: resposta_simulada
            )
        )
    )

    monkeypatch.setattr(
        "app.llm_client.create_llm_client",
        lambda: cliente_simulado,
    )
    monkeypatch.setattr(
        "app.llm_client.get_model",
        lambda: "modelo-teste",
    )
    monkeypatch.setattr(
        "app.llm_client.build_messages",
        lambda texto: [{"role": "user", "content": texto}],
    )

    with pytest.raises(
        RuntimeError,
        match="O modelo retornou uma resposta vazia.",
    ):
        classify_request("Solicito reembolso.")


def test_processa_resposta_simulada(monkeypatch):
    mensagem = "Solicito reembolso de uma viagem."
    chamada = {}

    resposta_simulada = SimpleNamespace(
        choices=[
            SimpleNamespace(
                message=SimpleNamespace(
                    content="Categoria: Reembolsos"
                )
            )
        ]
    )

    def criar_resposta(**kwargs):
        chamada.update(kwargs)
        return resposta_simulada

    cliente_simulado = SimpleNamespace(
        chat=SimpleNamespace(
            completions=SimpleNamespace(
                create=criar_resposta
            )
        )
    )

    monkeypatch.setenv("LLM_TEMPERATURE", "0.7")
    monkeypatch.setenv("LLM_MAX_TOKENS", "1500")

    monkeypatch.setattr(
        "app.llm_client.create_llm_client",
        lambda: cliente_simulado,
    )
    monkeypatch.setattr(
        "app.llm_client.get_model",
        lambda: "modelo-teste",
    )
    monkeypatch.setattr(
        "app.llm_client.build_messages",
        lambda texto: [{"role": "user", "content": texto}],
    )

    resultado = classify_request(mensagem)

    assert resultado == "Categoria: Reembolsos"
    assert chamada["temperature"] == 0.7
    assert chamada["max_tokens"] == 1500
    assert "extra_body" not in chamada


def test_nao_envia_parametros_quando_nao_configurados(monkeypatch):
    monkeypatch.delenv("LLM_TEMPERATURE", raising=False)
    monkeypatch.delenv("LLM_MAX_TOKENS", raising=False)

    configuracoes = get_generation_settings()

    assert configuracoes == {}


def test_carrega_configuracoes_de_geracao(monkeypatch):
    monkeypatch.setenv("LLM_TEMPERATURE", "0.7")
    monkeypatch.setenv("LLM_MAX_TOKENS", "1500")

    configuracoes = get_generation_settings()

    assert configuracoes == {
        "temperature": 0.7,
        "max_tokens": 1500,
    }


def test_rejeita_temperatura_fora_do_intervalo(monkeypatch):
    monkeypatch.setenv("LLM_TEMPERATURE", "2.5")
    monkeypatch.setenv("LLM_MAX_TOKENS", "1000")

    with pytest.raises(
        ValueError,
        match="temperatura deve estar entre 0 e 2",
    ):
        get_generation_settings()


def test_rejeita_limite_de_tokens_invalido(monkeypatch):
    monkeypatch.setenv("LLM_TEMPERATURE", "0.2")
    monkeypatch.setenv("LLM_MAX_TOKENS", "0")

    with pytest.raises(
        ValueError,
        match="limite de tokens deve ser maior que zero",
    ):
        get_generation_settings()


def test_rejeita_configuracoes_nao_numericas(monkeypatch):
    monkeypatch.setenv("LLM_TEMPERATURE", "invalido")
    monkeypatch.setenv("LLM_MAX_TOKENS", "1000")

    with pytest.raises(
        ValueError,
        match="parâmetros de geração estão configurados incorretamente",
    ):
        get_generation_settings()
