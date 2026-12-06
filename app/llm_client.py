

import logging
import os

from dotenv import load_dotenv
from openai import (
    OpenAI,
    DefaultHttpxClient,
    AuthenticationError,
    APITimeoutError,
    APIConnectionError,
    APIStatusError,
)

from app.prompts import build_messages


load_dotenv()

logger = logging.getLogger(__name__)


def create_llm_client() -> OpenAI:
    """
    Cria o cliente para comunicação com a LLM institucional.
    """

    base_url = os.getenv("LLM_BASE_URL")
    api_key = os.getenv("LLM_API_KEY")

    if not base_url:
        raise ValueError("Configuração de acesso não encontrada.")

    if not api_key:
        raise ValueError("Credencial de acesso não configurada.")

    client = OpenAI(
        base_url=base_url,
        api_key=api_key,
        http_client=DefaultHttpxClient(verify=False),
        timeout=300.0,
    )

    return client


def get_model() -> str:
    """
    Recupera o nome do modelo configurado.
    """

    model = os.getenv("LLM_MODEL")

    if not model:
        raise ValueError("Modelo de linguagem não configurado.")

    return model


def get_generation_settings() -> dict:
    """
    Recupera e valida os parâmetros de geração configurados.
    Os parâmetros são opcionais. Quando não informados,
    o serviço institucional utiliza seus valores padrão.
    """

    raw_temperature = os.getenv("LLM_TEMPERATURE")
    raw_max_tokens = os.getenv("LLM_MAX_TOKENS")

    try:
        temperature = (
            float(raw_temperature)
            if raw_temperature and raw_temperature.strip()
            else None
        )

        max_tokens = (
            int(raw_max_tokens)
            if raw_max_tokens and raw_max_tokens.strip()
            else None
        )

    except ValueError as error:
        raise ValueError(
            "Os parâmetros de geração estão configurados incorretamente."
        ) from error

    settings = {}

    if temperature is not None:
        if not 0.0 <= temperature <= 2.0:
            raise ValueError(
                "A temperatura deve estar entre 0 e 2."
            )

        settings["temperature"] = temperature

    if max_tokens is not None:
        if max_tokens < 1:
            raise ValueError(
                "O limite de tokens deve ser maior que zero."
            )

        settings["max_tokens"] = max_tokens

    return settings


def classify_request(user_message: str) -> str:
    """
    Envia uma solicitação ao LLM e retorna a classificação.
    """

    if not user_message or not user_message.strip():
        raise ValueError("A solicitação não pode estar vazia.")

    logger.info("Iniciando processamento da solicitação.")

    try:
        client = create_llm_client()

        response = client.chat.completions.create(
            model=get_model(),
            messages=build_messages(user_message),
            **get_generation_settings(),
        )

        if not response.choices:
            logger.warning(
                "O modelo não retornou opções de resposta."
            )
            raise RuntimeError(
                "O modelo não retornou uma resposta válida."
            )

        result = response.choices[0].message.content

        if not result or not result.strip():
            logger.warning(
                "O modelo não retornou conteúdo válido."
            )
            raise RuntimeError(
                "O modelo retornou uma resposta vazia."
            )

        logger.info("Solicitação processada com sucesso.")

        return result.strip()

    except AuthenticationError as error:
        logger.error(
            "Falha de autenticação no serviço de linguagem."
        )
        raise RuntimeError(
            "A credencial de acesso foi rejeitada. "
            "Verifique a configuração."
        ) from error

    except APITimeoutError as error:
        logger.error(
            "Tempo limite excedido na comunicação com o serviço."
        )
        raise RuntimeError(
            "O serviço demorou muito para responder. "
            "Tente novamente mais tarde."
        ) from error

    except APIConnectionError as error:
        causa = error.__cause__

        tipo_causa = (
            type(causa).__name__
            if causa is not None
            else "Não identificada"
        )

        logger.error(
            "Falha de conexão com o serviço de linguagem. "
            "Causa técnica: %s",
            tipo_causa,
        )

        raise RuntimeError(
            "Não foi possível estabelecer comunicação "
            "com o serviço de linguagem."
        ) from error

    except APIStatusError as error:
        logger.error(
            "O serviço de linguagem retornou erro HTTP: %s",
            error.status_code,
        )

        if error.status_code >= 500:
            message = (
                "O serviço de linguagem está temporariamente "
                "indisponível. Tente novamente mais tarde."
            )
        else:
            message = (
                "O serviço não conseguiu processar a solicitação. "
                "Verifique as configurações de acesso."
            )

        raise RuntimeError(message) from error