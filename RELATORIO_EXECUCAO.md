# Relatório de Execução — P0

## 1. Evolução por nível 

### Nível Básico

Foi desenvolvido o Assistente de Triagem Administrativa e Financeira, uma aplicação em Python com interface Streamlit, integrada à LLM institucional.

A aplicação recebe solicitações em linguagem natural, envia o conteúdo ao modelo e apresenta uma análise com classificação, resumo, informações relevantes e sugestão de encaminhamento.

Foi construída uma imagem Docker e realizada a execução no ambiente Devel. A integração com a LLM institucional foi validada por meio de uma solicitação real, e também foi verificada a validação de entrada vazia na interface.

### Nível Intermediário

A ser desenvolvido. Está previsto o aperfeiçoamento da organização do código e o tratamento de erros de configuração, autenticação, comunicação e resposta do modelo.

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

## 3. Testes e resultados

| Teste | Entrada ou situação | Resultado esperado | Resultado obtido |
|---|---|---|---|
| Integração real com a LLM | Solicitação de reembolso de viagem a trabalho, com notas fiscais disponíveis. | Classificar a solicitação, resumir as informações e sugerir um encaminhamento. | A LLM institucional retornou uma análise organizada, com categoria, resumo, informações relevantes e encaminhamento sugerido. |
| Validação de entrada vazia | Campo de solicitação deixado em branco. | Impedir o envio e apresentar uma mensagem de orientação. | A aplicação exibiu a mensagem: "Digite uma solicitação antes de continuar." | 

## 4. Falhas e limitações

### Dificuldade na integração com a LLM institucional

- **O que aconteceu:** durante os primeiros testes, houve dificuldades para estabelecer a comunicação com a LLM institucional.
- **Como foi identificado:** a aplicação não conseguia obter inicialmente uma resposta do serviço durante as tentativas de integração.
- **Como foi tratado:** foram realizados ajustes na configuração do cliente e nas variáveis de ambiente, além de testes no ambiente Devel até obter uma resposta real da LLM.
- **Situação atual:** a integração foi validada com sucesso no ambiente Devel. A disponibilidade do serviço institucional continua sendo uma dependência externa da aplicação. 

## 5. Uso de IA no desenvolvimento

**Ferramenta utilizada:** ChatGPT.

**Tarefas delegadas:**
- Apoio na definição do problema e no planejamento da solução.
- Orientação na implementação da aplicação e integração com a LLM institucional.
- Apoio na configuração do Docker e na execução no ambiente Devel.
- Orientação na elaboração da documentação e nos testes.

**Resultados aproveitados:** orientações técnicas, sugestões de organização do código, configuração do ambiente e estruturação da documentação.

**Correções ou alterações realizadas:** as sugestões foram analisadas e ajustadas conforme as necessidades do projeto e as instruções do programa.

**Forma de verificação:** execução da aplicação, testes reais com a LLM institucional, validação de entrada vazia e conferência dos arquivos e resultados obtidos. 

## 6. Reflexão final

**Principal aprendizado:** compreender na prática o processo de desenvolvimento de uma aplicação Python integrada a uma LLM, desde a definição do problema até a execução em um ambiente com Docker.

**Competência mais desenvolvida:** integração de serviços de inteligência artificial por meio de API e configuração de ambientes de execução.

**Aspecto que ainda precisa ser aprimorado:** aprofundar o tratamento de erros, a organização do código e a implementação de testes automatizados. 

> Esta reflexão é parcial e será revisada ao término dos níveis Intermediário e Avançado.