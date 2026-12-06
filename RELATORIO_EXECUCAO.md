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

Após a atualização da imagem Docker, a aplicação foi executada novamente no ambiente Devel. A integração real com a LLM e a validação de entrada vazia foram testadas com sucesso na versão Intermediária.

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
| Validação de entrada vazia — Básico | Campo de solicitação deixado em branco. | Impedir o envio e apresentar uma mensagem de orientação. | A aplicação exibiu a mensagem: "Digite uma solicitação antes de continuar." |
| Integração real com a LLM — Intermediário | Solicitação de reembolso de despesa de viagem realizada a trabalho. | Classificar, resumir e sugerir encaminhamento. | Teste realizado com sucesso no Devel. A LLM classificou a solicitação como Reembolsos, apresentou o resumo, identificou
