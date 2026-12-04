import os

from dotenv import load_dotenv
from openai import OpenAI, DefaultHttpxClient


load_dotenv()


def create_llm_client() -> OpenAI:
    """
    Cria o cliente para comunicação com a LLM institucional.
    """

    base_url = os.getenv("LLM_BASE_URL")
    api_key = os.getenv("LLM_API_KEY")

    if not base_url:
        raise ValueError("LLM_BASE_URL não configurada.")

    if not api_key:
        raise ValueError("LLM_API_KEY não configurada.")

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
        raise ValueError("LLM_MODEL não configurado.")

    return model


from app.prompts import build_messages



def classify_request(user_message: str) -> str:
    """
    Envia uma solicitação ao LLM e retorna a classificação.
    """

    if not user_message or not user_message.strip():
        raise ValueError("A solicitação não pode estar vazia.")

    client = create_llm_client()

    response = client.chat.completions.create(
        model=get_model(),
        messages=build_messages(user_message),
    )

    result = response.choices[0].message.content

    if not result:
        raise ValueError("O modelo retornou uma resposta vazia.")

    return result.strip()

