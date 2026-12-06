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

Foram implementadas configurações externas para os parâmetros de geração da LLM, permitindo ajustar a temperatura e o limite de tokens por meio das variáveis de ambiente `LLM_TEMPERATURE` e `LLM_MAX_TOKENS`, sem modificar diretamente o núcleo da aplicação. Quando essas variáveis não estão configuradas, a aplicação não envia esses parâmetros à API, permitindo que o serviço institucional utilize suas configurações padrão.

Também foram implementados registros de execução (logs) para acompanhar o início e a conclusão do processamento, além de identificar falhas de autenticação, timeout, comunicação, erros HTTP e respostas inválidas. Os registros utilizam mensagens genéricas, sem armazenar solicitações, respostas do modelo, credenciais ou dados sensíveis.

Foi criada uma suíte de testes automatizados com Pytest e mocks, contemplando a validação de entrada, o processamento de respostas simuladas, a validação das configurações de geração e o tratamento de valores inválidos. Os oito testes automatizados foram executados com sucesso, sem necessidade de chamadas reais à LLM.

Também foi validada a compilação dos arquivos Python modificados, bem como a verificação de formatação das alterações com `git diff --check`.

A imagem Docker do nível avançado foi construída e executada no ambiente Devel. A interface Streamlit iniciou corretamente e os registros de execução foram verificados no painel de logs.

A integração real com a LLM institucional foi validada por meio de uma solicitação de reembolso de viagem a trabalho. A aplicação recebeu a resposta do modelo e apresentou a classificação da solicitação como Reembolsos, o resumo, as informações relevantes, o encaminhamento sugerido ao Departamento Financeiro e a indicação sobre a necessidade de esclarecimentos.

Durante essa validação, ocorreu inicialmente uma resposta HTTP 504 (Gateway Timeout), seguida de uma nova tentativa automática que retornou HTTP 200 (OK). O processamento foi concluído com sucesso, conforme registrado nos logs da aplicação.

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
- **Justificativa:** a utilização do container permitiu disponibilizar a aplicação no ambiente institucional e validar sua execução em um ambiente diferente daquele utilizado durante o desenvolvimento.

### Decisão 4 — Tratamento de erros

- **Decisão tomada:** implementar tratamentos específicos para falhas de configuração, autenticação, comunicação e respostas do modelo.
- **Alternativa considerada:** utilizar um tratamento genérico para todas as exceções.
- **Justificativa:** tratamentos específicos permitem apresentar mensagens mais claras e adequadas a cada situação, melhorando a experiência de uso e evitando a exposição desnecessária de detalhes técnicos.

### Decisão 5 — Configurações externas e registros de execução

- **Decisão tomada:** disponibilizar os parâmetros de geração por meio de variáveis de ambiente e implementar registros de execução utilizando o módulo `logging` do Python.
- **Alternativa considerada:** manter os parâmetros fixos no código e não registrar os eventos de execução.
- **Justificativa:** a configuração externa permite ajustar o comportamento da geração sem modificar o núcleo da aplicação. Os logs auxiliam na identificação de falhas e no acompanhamento da execução, sem armazenar informações sensíveis.

## 3. Testes e resultados

| Teste | Entrada ou situação | Resultado esperado | Resultado obtido |
|---|---|---|---|
| Integração real com a LLM — Básico | Solicitação de reembolso de viagem a trabalho, com notas fiscais disponíveis. | Classificar a solicitação, resumir as informações e sugerir um encaminhamento. | A LLM institucional retornou uma análise organizada, com categoria, resumo, informações relevantes e encaminhamento sugerido. |
| Validação de entrada vazia — Básico | Campo de solicitação deixado em branco. | Impedir o envio e apresentar uma mensagem de orientação. | A aplicação exibiu a mensagem: "Digite uma solicitação antes de continuar." |
| Integração real com a LLM — Intermediário | Solicitação de reembolso de despesa de viagem realizada a trabalho. | Classificar, resumir e sugerir encaminhamento. | Teste realizado com sucesso no Devel. A LLM classificou a solicitação como Reembolsos, apresentou o resumo, identificou informações relevantes e sugeriu o encaminhamento ao Departamento Financeiro. |
| Validação de entrada vazia — Intermediário | Campo de solicitação deixado em branco. | Impedir o envio e apresentar uma mensagem de orientação. | Teste realizado com sucesso no Devel, com apresentação da mensagem de orientação. |
| Simulação de falhas — Intermediário | Configurações ausentes, credencial inválida, timeout, falha de conexão e indisponibilidade HTTP 503. | Apresentar mensagens compreensíveis para cada situação. | Cenários verificados por meio de testes simulados, sem chamadas reais ao serviço institucional. |
| Validação de respostas — Intermediário | Resposta sem opções ou com conteúdo vazio. | Identificar respostas inválidas e apresentar mensagens adequadas. | Tratamentos implementados e cenários simulados com sucesso. |
| `test_rejeita_entrada_vazia` — Avançado | Solicitação contendo apenas espaços. | Rejeitar a entrada e apresentar uma mensagem de validação. | Teste aprovado com Pytest. |
| `test_rejeita_resposta_vazia` — Avançado | Resposta simulada com conteúdo vazio. | Identificar a resposta inválida e gerar o erro esperado. | Teste aprovado com mock. |
| `test_processa_resposta_simulada` — Avançado | Solicitação de reembolso e resposta simulada da LLM. | Processar a resposta e encaminhar corretamente os parâmetros de geração configurados. | Teste aprovado. A resposta simulada e os parâmetros configurados foram verificados. |
| `test_nao_envia_parametros_quando_nao_configurados` — Avançado | Variáveis opcionais de geração ausentes. | Retornar configurações vazias, sem enviar parâmetros adicionais à API. | Teste aprovado. |
| `test_carrega_configuracoes_de_geracao` — Avançado | Temperatura 0.7 e limite de 1500 tokens. | Carregar os parâmetros informados no ambiente. | Teste aprovado. |
| `test_rejeita_temperatura_fora_do_intervalo` — Avançado | Temperatura 2.5. | Rejeitar valor fora do intervalo permitido. | Teste aprovado. |
| `test_rejeita_limite_de_tokens_invalido` — Avançado | Limite de tokens igual a zero. | Rejeitar valor inválido. | Teste aprovado. |
| `test_rejeita_configuracoes_nao_numericas` — Avançado | Temperatura com valor não numérico. | Identificar configuração inválida. | Teste aprovado. |
| Compilação Python — Avançado | Arquivos `app/llm_client.py` e `app/main.py`. | Não apresentar erros de sintaxe. | Compilação concluída sem erros. |
| Verificação de alterações — Avançado | Execução de `git diff --check`. | Identificar problemas de espaços em branco e formatação nas alterações. | Comando executado sem apontamentos. |
| Execução Docker — Avançado | Construção da imagem e inicialização do container no Devel. | Disponibilizar a aplicação pela porta 8080. | Imagem construída e container iniciado com sucesso. Interface Streamlit acessível. |
| Registros de execução — Avançado | Processamento de uma solicitação no ambiente Devel. | Registrar o início do processamento e eventuais falhas sem expor informações sensíveis. | Logs verificados no Devel, incluindo início, tentativas automáticas de reconexão e registro de processamento bem-sucedido. |
| Integração real com a LLM — Avançado | Solicitação de reembolso enviada pela interface da aplicação. | Receber e apresentar a análise gerada pelo modelo. | Teste realizado com sucesso no Devel. A LLM retornou a classificação Reembolsos, resumo, informações relevantes, encaminhamento sugerido ao Departamento Financeiro e indicação sobre a necessidade de esclarecimentos. |

## 4. Ambiente e tecnologias utilizadas

- **Linguagem:** Python 3.11.
- **Interface:** Streamlit 1.67.0.
- **Integração com LLM:** OpenAI Python SDK 3.57.0.
- **Gerenciamento de variáveis de ambiente:** python-dotenv 1.2.4.
- **Testes automatizados:** Pytest 9.2.0.
- **Containerização:** Docker.
- **Versionamento:** Git e GitHub.
- **Ambiente de execução:** Devel LLM Portal.

As dependências estão especificadas no arquivo `requirements.txt`, e o arquivo `.env.example` apresenta as variáveis necessárias para configuração da aplicação, sem armazenar credenciais pessoais.

## 5. Limitações e pendências

- A qualidade da triagem depende das informações fornecidas pelo usuário e da resposta gerada pelo modelo.
- O encaminhamento apresentado é uma sugestão e deve ser conferido por uma pessoa responsável.
- A aplicação não realiza aprovações, pagamentos ou decisões financeiras.
- A execução depende da disponibilidade do serviço institucional de LLM.
- A execução local depende da possibilidade de resolução e acesso ao endereço institucional da API. A integração foi validada no ambiente Devel.
- A validação de reprodutibilidade em ambiente limpo ainda precisa ser realizada, seguindo as instruções do README, para confirmar que outra pessoa consegue preparar o ambiente, configurar o acesso ao LLM e executar a aplicação sem auxílio.

A conclusão da etapa avançada foi registrada por meio das implementações, testes automatizados, validações no ambiente Devel e documentação do projeto. A entrega final ainda depende da consolidação do histórico Git, publicação da tag `p0-avancado` e disponibilização do vídeo de demonstração.