# Relatório de Execução — P0

## 1. Evolução por nível

### Nível Básico

Foi desenvolvido o Assistente de Triagem Administrativa e Financeira, uma aplicação em Python com interface Streamlit, integrada à LLM institucional.

A aplicação recebe solicitações em linguagem natural, envia o conteúdo ao modelo e apresenta uma análise com classificação, resumo, informações relevantes e sugestão de encaminhamento.

Foi construída uma imagem Docker e realizada a execução no ambiente Devel. A integração com a LLM institucional foi validada por meio de uma solicitação real, e também foi verificada a validação de entrada vazia na interface.

### Nível Intermediário

Foi aperfeiçoada a organização do código, mantendo a separação entre a interface da aplicação e a comunicação com a LLM.

Foram implementados tratamentos para situações previsíveis, incluindo configurações de acesso ausentes, credenciais inválidas, timeout, falhas de comunicação, indisponibilidade do serviço e respostas vazias ou inesperadas.

Na interface Streamlit, foram ajustadas as mensagens de erro para apresentar orientações compreensíveis ao usuário, evitando a exposição de detalhes técnicos em situações inesperadas.

Os cenários de falha foram verificados por meio de testes simulados, sem necessidade de realizar chamadas reais à LLM. Também foi validada a compilação dos arquivos Python modificados.

### Nível Avançado

A ser desenvolvido. Está prevista a implementação de testes automatizados com Pytest e mocks, além da consolidação da entrega e da documentação.

## 2. Decisões principais

### Decisão 1 — Escolha do problema

- **Decisão tomada:** desenvolver um Assistente de Triagem Administrativa e Financeira.
- **Alternativa considerada:** criar uma aplicação genérica de perguntas e respostas.
- **Justificativa:** o problema escolhido representa uma necessidade concreta de organizar solicitações recebidas em linguagem natural e possui relação com atividades administrativas e financeiras.

### Decisão 2 — Utilização de uma LLM

- **Decisão tomada:** utilizar a LLM institucional para interpretar as solicitações e gerar a análise.
- **Alternativa considerada:** utilizar regras fixas e palavras-chave para classificar os textos.
- **Justificativa:** a LLM permite interpretar diferentes formas de descrever uma solicitação, considerando seu contexto, em vez de depender exclusivamente de palavras previamente definidas.

### Decisão 3 — Utilização do Docker e ambiente Devel

- **Decisão tomada:** empacotar a aplicação em uma imagem Docker e executá-la no ambiente Devel.
- **Alternativa considerada:** executar a aplicação somente no ambiente local.
- **Justificativa:** a utilização do container permitiu disponibilizar a aplicação no ambiente institucional e validar a integração com a LLM.

### Decisão 4 — Tratamento de erros

- **Decisão tomada:** implementar tratamentos específicos para falhas de configuração, autenticação, comunicação e respostas do modelo.
- **Alternativa considerada:** utilizar um tratamento genérico para todas as exceções.
- **Justificativa:** tratamentos específicos permitem apresentar mensagens mais claras e adequadas a cada situação, melhorando a experiência de uso e evitando a exposição desnecessária de detalhes técnicos.

## 3. Testes e resultados

| Teste | Entrada ou situação | Resultado esperado | Resultado obtido |
|---|---|---|---|
| Integração real com a LLM — Básico | Solicitação de reembolso de viagem a trabalho, com notas fiscais disponíveis. | Classificar a solicitação, resumir as informações e sugerir um encaminhamento. | A LLM institucional retornou uma análise organizada, com categoria, resumo, informações relevantes e encaminhamento sugerido. |
| Validação de entrada vazia | Campo de solicitação deixado em branco. | Impedir o envio e apresentar uma mensagem de orientação. | A aplicação exibiu a mensagem: "Digite uma solicitação antes de continuar." |
| Configuração ausente | Endereço da API não configurado. | Informar que a configuração de acesso não foi encontrada. | Mensagem de configuração ausente apresentada corretamente. |
| Credencial ausente ou inválida | Credencial não configurada ou rejeitada pelo serviço simulado. | Apresentar uma mensagem de orientação sobre a credencial. | Mensagens específicas apresentadas corretamente nos testes. |
| Timeout | Simulação de demora excessiva na resposta. | Informar que o serviço demorou para responder. | Mensagem de timeout apresentada corretamente. |
| Falha de comunicação | Simulação de falha de conexão. | Informar que não foi possível estabelecer comunicação com o serviço. | Mensagem de falha de comunicação apresentada corretamente. |
| Serviço indisponível | Simulação de resposta HTTP 503. | Informar que o serviço está temporariamente indisponível. | Mensagem de indisponibilidade apresentada corretamente. |
| Resposta sem opções | Modelo sem opções de resposta. | Identificar que não houve resposta válida. | Erro de resposta inválida identificado corretamente. |
| Resposta vazia | Modelo retorna conteúdo vazio. | Informar que a resposta não possui conteúdo. | Mensagem de resposta vazia apresentada corretamente. |
| Compilação dos arquivos | Verificação de sintaxe dos arquivos Python modificados. | Não apresentar erros de compilação. | Compilação concluída sem erros. |

Os testes de configuração e de falhas da API foram realizados por simulações. Eles não representam chamadas reais ao serviço institucional.

## 4. Falhas e limitações

### Dificuldade na integração com a LLM institucional

- **O que aconteceu:** durante os primeiros testes, houve dificuldades para estabelecer a comunicação com a LLM institucional.
- **Como foi identificado:** a aplicação não conseguia obter inicialmente uma resposta do serviço durante as tentativas de integração.
- **Como foi tratado:** foram realizados ajustes na configuração do cliente e nas variáveis de ambiente, além de testes no ambiente Devel até obter uma resposta real da LLM.
- **Situação atual:** a integração foi validada com sucesso no ambiente Devel. A disponibilidade do serviço institucional continua sendo uma dependência externa da aplicação.

### Limitação de conexão no ambiente local

- **O que aconteceu:** durante a validação local da versão intermediária, o computador não conseguiu resolver o endereço institucional `llm-internal.softex`.
- **Como foi identificado:** o diagnóstico apresentou uma falha de conexão (`APIConnectionError`) e o comando de verificação de rede indicou falha na resolução do nome do servidor.
- **Como foi tratado:** foi realizada a verificação da resolução do endereço e identificada a limitação de acesso no ambiente local.
- **Situação atual:** não foi possível realizar uma nova chamada real à LLM pelo ambiente local. A validação da integração deve ocorrer em um ambiente com acesso ao serviço institucional.

## 5. Uso de IA no desenvolvimento

**Ferramenta utilizada:** ChatGPT.

**Tarefas delegadas:**
- Apoio na definição do problema e no planejamento da solução.
- Orientação na implementação da aplicação e integração com a LLM institucional.
- Apoio na configuração do Docker e na execução no ambiente Devel.
- Orientação na elaboração da documentação e nos testes.
- Apoio na implementação dos tratamentos de erros e na interpretação dos resultados dos testes.

**Resultados aproveitados:** orientações técnicas, sugestões de organização do código, configuração do ambiente, tratamento de exceções e estruturação da documentação.

**Correções ou alterações realizadas:** as sugestões foram analisadas e ajustadas conforme as necessidades do projeto e as instruções do programa.

**Forma de verificação:** execução da aplicação, testes reais com a LLM institucional no nível Básico, simulações de falhas no nível Intermediário, validação de entrada vazia e conferência dos arquivos e resultados obtidos.

## 6. Reflexão final

**Principal aprendizado:** compreender na prática o processo de desenvolvimento de uma aplicação Python integrada a uma LLM, desde a definição do problema até a execução em um ambiente com Docker.

**Competência mais desenvolvida:** integração de serviços de inteligência artificial por meio de API, organização do código e tratamento de erros.

**Aspecto que ainda precisa ser aprimorado:** aprofundar a implementação de testes automatizados, a validação de cenários e a consolidação da aplicação para entrega.

> Esta reflexão é parcial e será revisada ao término dos níveis Intermediário e Avançado.
