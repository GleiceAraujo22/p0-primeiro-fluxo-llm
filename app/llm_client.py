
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


def classify_request(user_message: str) -> str:
    """
    Envia uma solicitação ao LLM e retorna a classificação.
    """

    if not user_message or not user_message.strip():
        raise ValueError("A solicitação não pode estar vazia.")

    try:
        client = create_llm_client()

        response = client.chat.completions.create(
            model=get_model(),
            messages=build_messages(user_message),
        )

        if not response.choices:
            raise RuntimeError(
                "O modelo não retornou uma resposta válida."
            )

        result = response.choices[0].message.content

        if not result or not result.strip():
            raise RuntimeError(
                "O modelo retornou uma resposta vazia."
            )

        return result.strip()

    except AuthenticationError as error:
        raise RuntimeError(
            "A credencial de acesso foi rejeitada. "
            "Verifique a configuração."
        ) from error

    except APITimeoutError as error:
        raise RuntimeError(
            "O serviço demorou muito para responder. "
            "Tente novamente mais tarde."
        ) from error

    except APIConnectionError as error:
        raise RuntimeError(
            "Não foi possível estabelecer comunicação "
            "com o serviço de linguagem."
        ) from error

    except APIStatusError as error:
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

