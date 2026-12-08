# P0 — Primeiro fluxo com LLM

![Status](https://img.shields.io/badge/Status-Entrega%20em%20consolida%C3%A7%C3%A3o-orange)
![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.67.0-red?logo=streamlit&logoColor=white)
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
- Streamlit 1.67.0
- OpenAI Python SDK 3.57.0
- python-dotenv 1.2.4
- Pytest 9.2.0
- Docker
- Git e GitHub
- API institucional de LLM

## Como executar

A aplicação é disponibilizada como uma interface web por meio do ambiente Devel. O container executa o Streamlit e expõe a porta **8080**.

### Pré-requisitos

- Git.
- Docker.
- Acesso à plataforma Devel LLM.
- Acesso ao serviço institucional de LLM.

### Preparar a imagem Docker

Clone o repositório:

```bash
git clone https://github.com/GleiceAraujo22/p0-primeiro-fluxo-llm.git
cd p0-primeiro-fluxo-llm
```

Construa a imagem:

```bash
docker build -t assistente-triagem:p0-avancado .
```

Crie uma tag para a imagem usando o identificador disponibilizado para sua conta no Devel:

```bash
docker tag assistente-triagem:p0-avancado <identificador-da-imagem>:p0-avancado
```

Exporte a imagem para um arquivo TAR:

```bash
docker save -o assistente-triagem-p0-avancado.tar <identificador-da-imagem>:p0-avancado
```

Envie o arquivo TAR pelo botão **Enviar container** no portal Devel. Configure a porta do container como `8080` e informe as variáveis de ambiente necessárias na área correspondente do portal.

### Variáveis de ambiente

Configure no Devel as variáveis necessárias para a comunicação com o serviço institucional:

| Variável | Finalidade | Obrigatoriedade |
|---|---|---|
| `LLM_BASE_URL` | Endereço base da API institucional | Obrigatória |
| `LLM_MODEL` | Identificador do modelo disponibilizado | Obrigatória |
| `LLM_API_KEY` | Chave ou valor de autenticação fornecido para o ambiente | Obrigatória |
| `LLM_TEMPERATURE` | Controla a temperatura da geração | Opcional |
| `LLM_MAX_TOKENS` | Define o limite máximo de tokens da resposta | Opcional |

Os parâmetros de geração podem ser ajustados por meio das variáveis opcionais, sem necessidade de modificar o código da aplicação.

Quando `LLM_TEMPERATURE` e `LLM_MAX_TOKENS` não são informadas, a aplicação não envia esses parâmetros à API, permitindo que o serviço institucional utilize suas configurações padrão.

O arquivo `.env.example` apresenta as variáveis esperadas e exemplos de configuração, sem armazenar credenciais pessoais.

Não publique credenciais, tokens ou o arquivo local `.env` no GitHub.

### Acessar a aplicação

Após iniciar o container no Devel, utilize a opção de acesso à porta **8080/tcp** exibida no painel do container. A interface do Assistente de Triagem será aberta no navegador.

A disponibilidade da análise depende também de o serviço institucional de LLM estar acessível no ambiente.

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
- Validação de entrada vazia.

### Nível Intermediário

Foram realizados testes simulados para verificar o tratamento de falhas:

- Configuração de acesso ausente.
- Credencial de acesso ausente ou inválida.
- Tempo limite excedido (timeout).
- Falha de comunicação com o serviço.
- Indisponibilidade do serviço (HTTP 503).
- Resposta sem opções ou conteúdo vazio.

Também foi validada a compilação dos arquivos Python modificados.

Após a atualização da imagem Docker, foram realizados testes no ambiente Devel:

- Integração real com a LLM: solicitação de reembolso classificada como Reembolsos, com resumo, identificação de informações relevantes e sugestão de encaminhamento ao Departamento Financeiro.
- Entrada vazia: processamento bloqueado corretamente, com apresentação de mensagem de orientação.

### Nível Avançado

Foram implementados parâmetros de geração configuráveis por variáveis de ambiente, registros de execução (logs) e testes automatizados com Pytest e mocks.

Validações realizadas:

- Oito testes automatizados aprovados.
- Processamento de resposta simulada sem chamada real à LLM.
- Validação das configurações de geração.
- Rejeição de parâmetros inválidos.
- Verificação da omissão dos parâmetros opcionais quando não configurados.
- Compilação dos arquivos Python.
- Verificação das alterações com `git diff --check`.
- Construção e inicialização da imagem Docker no ambiente Devel.
- Verificação dos logs de execução, incluindo o registro de sucesso.

A integração real com a LLM institucional também foi validada no Devel. Uma solicitação de reembolso foi processada com sucesso, apresentando classificação, resumo, informações relevantes, encaminhamento sugerido e indicação sobre a necessidade de esclarecimentos.

Durante o processamento, ocorreu inicialmente uma resposta HTTP 504 (Gateway Timeout). O SDK realizou uma nova tentativa, que recebeu HTTP 200 (OK), e a aplicação concluiu o processamento corretamente.

## Limitações conhecidas

- A qualidade da triagem depende das informações fornecidas e da resposta do modelo.
- O encaminhamento é uma sugestão e deve ser conferido por uma pessoa responsável.
- A aplicação não realiza aprovações, pagamentos ou decisões financeiras.
- A execução depende da disponibilidade do serviço institucional de LLM.
- A execução local depende da possibilidade de resolução e acesso ao endereço institucional da API. A validação da integração deve ocorrer em ambiente com acesso ao serviço.
- A validação da reprodutibilidade em ambiente limpo ainda deve ser realizada, seguindo as instruções deste README. 

## Vídeo de demonstração

O vídeo apresenta a proposta do Assistente de Triagem Administrativa e Financeira, seu funcionamento, a estrutura técnica do projeto, a evolução dos três níveis e as validações realizadas.

**Assista à demonstração:** [Vídeo de apresentação do projeto P0](https://youtu.be/UhYNJcOMus4)

## Evolução do projeto

- [x] Nível Básico — primeiro fluxo funcional validado.
- [x] Nível Intermediário — organização do código e tratamento de erros implementados e validados.
- [x] Nível Avançado — configurações externas, logs, testes automatizados e integração real validados.

## Status

Níveis Básico, Intermediário e Avançado concluídos. Entrega final em consolidação.