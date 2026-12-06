# P0 — Primeiro fluxo com LLM

![Status](https://img.shields.io/badge/Status-Em%20desenvolvimento-orange)
![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Interface%20Web-red?logo=streamlit&logoColor=white)
![LLM](https://img.shields.io/badge/LLM-Integração-purple)
![GitHub](https://img.shields.io/badge/GitHub-Versionamento-black?logo=github)

## Sobre o projeto

Projeto desenvolvido como parte do Programa de Capacitação em Desenvolvimento de Agentes de IA.

O **Assistente de Triagem Administrativa e Financeira** recebe solicitações escritas em linguagem natural, utiliza um Large Language Model (LLM) para interpretar o conteúdo e apresenta uma classificação, um resumo e uma sugestão de encaminhamento.

A aplicação apoia a triagem inicial. Ela não aprova solicitações nem toma decisões financeiras.

## Objetivo

Facilitar a compreensão e o encaminhamento inicial de solicitações administrativas e financeiras, organizando informações que chegam em texto livre.

## Funcionamento

1. A pessoa descreve uma solicitação na interface.
2. A aplicação prepara as instruções e envia a mensagem ao LLM institucional.
3. O modelo interpreta o texto e organiza as informações.
4. A aplicação apresenta o resultado da triagem.

A resposta contempla:
- Categoria da solicitação.
- Resumo.
- Informações relevantes mencionadas.
- Encaminhamento sugerido.
- Indicação sobre a necessidade de esclarecimentos.

## Tecnologias

- Python 3.11
- Streamlit
- OpenAI Python SDK
- python-dotenv
- Docker
- Git e GitHub
- API institucional de LLM

## Como executar

A aplicação é disponibilizada como uma interface web por meio do ambiente Devel. O container executa o Streamlit e expõe a porta **8080**.

### Pré-requisitos

- Git.
- Docker.
- Acesso à plataforma Devel LLM.

### Preparar a imagem Docker

Clone o repositório:

```bash
git clone https://github.com/GleiceAraujo22/p0-primeiro-fluxo-llm.git
cd p0-primeiro-fluxo-llm
```

Construa a imagem:

```bash
docker build -t assistente-triagem:p0-intermediario .
```

Crie uma tag para a imagem usando o identificador de imagem disponibilizado para sua conta no Devel:

```bash
docker tag assistente-triagem:p0-intermediario <identificador-da-imagem>:p0-intermediario
```

Exporte a imagem para um arquivo TAR:

```bash
docker save -o assistente-triagem.tar <identificador-da-imagem>:p0-intermediario
```

Envie o arquivo TAR pelo botão **Enviar container** no portal Devel. Configure a porta do container como `8080` e informe as variáveis de ambiente necessárias na área correspondente do portal.

### Variáveis de ambiente

Configure no Devel as mesmas variáveis utilizadas pela aplicação:

| Variável | Finalidade |
|---|---|
| `LLM_BASE_URL` | Endereço base da API institucional |
| `LLM_MODEL` | Identificador do modelo disponibilizado |
| `LLM_API_KEY` | Chave ou valor de autenticação fornecido para o ambiente |

Os valores devem seguir as orientações e configurações disponibilizadas na plataforma institucional. Não publique credenciais, tokens ou o arquivo local `.env` no GitHub.

O arquivo `.env.example` apresenta os nomes das variáveis esperadas, sem armazenar credenciais pessoais.

### Acessar a aplicação

Após iniciar o container no Devel, utilize a opção de acesso à porta **8080/tcp** exibida no painel do container. A interface do Assistente de Triagem será aberta no navegador.

A disponibilidade da análise depende também de o serviço de LLM institucional estar acessível no ambiente.

## Exemplo de uso

**Entrada:**

> Preciso solicitar o reembolso de uma viagem a trabalho realizada na semana passada. Tenho as notas fiscais das despesas, mas ainda não sei qual é o procedimento para encaminhar a solicitação.

**Resultado esperado:** uma triagem organizada com categoria, resumo, informações relevantes, encaminhamento sugerido e indicação sobre a necessidade de esclarecimentos. A resposta é gerada pelo modelo a partir do texto informado.

## Validações realizadas

### Nível Básico

- Construção da imagem Docker.
- Inicialização do container no ambiente Devel.
- Acesso à interface web pela porta 8080.
- Envio de uma solicitação de teste.
- Recebimento e apresentação da resposta gerada pelo LLM institucional.

### Nível Intermediário

Foram realizados testes simulados para verificar o tratamento de falhas:

- Configuração de acesso ausente.
- Credencial ausente ou inválida.
- Tempo limite excedido (timeout).
- Falha de comunicação com o serviço.
- Indisponibilidade do serviço (HTTP 503).
- Resposta sem opções ou conteúdo vazio.

Também foi validada a compilação dos arquivos Python modificados.

Após a atualização da imagem Docker, foram realizados testes no ambiente Devel:

- **Integração real com a LLM:** solicitação de reembolso classificada como Reembolsos, com resumo, identificação de informações relevantes e sugestão de encaminhamento ao Departamento Financeiro.
- **Entrada vazia:** processamento bloqueado corretamente, com apresentação de mensagem de orientação.

## Limitações conhecidas

- A qualidade da triagem depende das informações fornecidas e da resposta do modelo.
- O encaminhamento é uma sugestão e deve ser conferido por uma pessoa responsável.
- A aplicação não realiza aprovações, pagamentos ou decisões financeiras.
- A execução depende da disponibilidade do serviço institucional de LLM.
- A execução local depende da possibilidade de resolução e acesso ao endereço institucional da API. A validação da integração deve ocorrer em ambiente com acesso ao serviço.

## Evolução do projeto

- [x] Nível Básico — primeiro fluxo funcional validado.
- [x] Nível Intermediário — organização do código e tratamento de erros implementados; validações realizadas no ambiente Devel.
- [ ] Nível Avançado — testes automatizados com Pytest e mocks, além da consolidação da entrega.

## Status

Nível intermediário concluído; nível avançado em desenvolvimento.
