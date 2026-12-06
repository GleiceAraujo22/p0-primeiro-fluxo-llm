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

Foram implementadas configurações externas para os parâmetros de geração da LLM, permitindo ajustar a temperatura e o limite de tokens por meio das variáveis de ambiente `LLM_TEMPERATURE` e `LLM_MAX_TOKENS`, sem modificar diretamente o núcleo da aplicação. Quando essas variáveis não estão configuradas, a aplicação utiliza os parâmetros padrão disponibilizados pelo serviço institucional.

Também foram implementados registros de execução (logs) para acompanhar o início e a conclusão do processamento, além de identificar falhas de autenticação, timeout, comunicação, erros HTTP e respostas inválidas. Os registros utilizam mensagens genéricas, sem armazenar solicitações, respostas do modelo, credenciais ou dados sensíveis.

Foi criada uma suíte de testes automatizados com Pytest e mocks, contemplando a validação de entrada, o processamento de respostas simuladas, a validação das configurações de geração e o tratamento de valores inválidos. Os oito testes automatizados foram executados com sucesso, sem necessidade de chamadas reais à LLM.

Também foi validada a compilação dos arquivos Python modificados, bem como a verificação de formatação das alterações com `git diff --check`.

A imagem Docker do nível avançado foi construída e executada no ambiente Devel. A interface Streamlit iniciou corretamente e os registros de execução foram verificados no painel de logs.

A integração real com a LLM institucional foi validada por meio de uma solicitação de reembolso de viagem a trabalho. A aplicação recebeu a resposta do modelo e apresentou a classificação da solicitação como Reembolsos, o resumo, as informações relevantes e o encaminhamento sugerido ao Departamento Financeiro.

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

## 3. Testes e resultados

| Teste | Entrada ou situação | Resultado esperado | Resultado obtido |
|---|---|---|---|
| Integração real com a LLM — Básico | Solicitação de reembolso de viagem a trabalho, com notas fiscais disponíveis. | Classificar a solicitação, resumir as informações e sugerir um encaminhamento. | A LLM institucional retornou uma análise organizada, com categoria, resumo, informações relevantes e encaminhamento sugerido. |
| Validação de entrada vazia — Básico | Campo de solicitação deixado em branco. | Impedir o envio e apresentar uma mensagem de orientação. | A aplicação exibiu a mensagem: "Digite uma solicitação antes de continuar." |
| Integração real com a LLM — Intermediário | Solicitação de reembolso de despesa de viagem realizada a trabalho. | Classificar, resumir e sugerir encaminhamento. | Teste realizado com sucesso no Devel. A LLM classificou a solicitação como Reembolsos, apresentou o resumo, identificou informações relevantes e sugeriu o encaminhamento ao Departamento Financeiro. |
| Validação de entrada vazia — Intermediário | Campo de solicitação deixado em branco. | Impedir o envio e apresentar uma mensagem de orientação. | Teste realizado com sucesso no Devel, com apresentação da mensagem de orientação. |
| Simulação de falhas — Intermediário | Configurações ausentes, credencial inválida, timeout, falha de conexão e indisponibilidade HTTP 503. | Apresentar mensagens compreensíveis para cada situação. | Cenários verificados por meio de testes simulados, sem chamadas reais ao serviço institucional. |
| Validação de respostas — Intermediário | Resposta sem opções ou com conteúdo vazio. | Identificar respostas inválidas e apresentar mensagens adequadas. | Tratamentos implementados e cenários simulados com sucesso. |
| Testes automatizados — Avançado | Execução da suíte `tests/test_llm_client.py` com Pytest e mocks. | Validar a lógica local sem chamadas reais à LLM. | Oito testes aprovados, contemplando entrada vazia, resposta simulada, resposta vazia, configurações opcionais, carregamento de parâmetros e rejeição de valores inválidos. |
| Configurações de geração — Avançado | Valores configurados e ausência de variáveis opcionais. | Carregar e validar parâmetros quando informados e permitir utilizar os padrões do serviço quando omitidos. | Testes aprovados, incluindo a verificação de que os parâmetros não são enviados quando não configurados. |
| Compilação Python — Avançado | Arquivos `app/llm_client.py` e `app/main.py`. | Não apresentar erros de sintaxe. | Compilação concluída sem erros. |
| Verificação de alterações — Avançado | Execução de `git diff --check`. | Identificar problemas de espaços em branco e formatação nas alterações. | Comando executado sem apontamentos. |
| Execução Docker — Avançado | Construção da imagem e inicialização do container no Devel. | Disponibilizar a aplicação pela porta 8080. | Imagem construída e container iniciado com sucesso. Interface Streamlit acessível. |
| Registros de execução — Avançado | Processamento de uma solicitação no ambiente Devel. | Registrar o início do processamento e eventuais falhas sem expor informações sensíveis. | Logs verificados no Devel, incluindo início, tentativas automáticas de reconexão e registro de processamento bem-sucedido. |
| Integração real com a LLM — Avançado | Solicitação de reembolso enviada pela interface da aplicação. | Receber e apresentar a análise gerada pelo modelo. | Teste realizado com sucesso no Devel. A LLM retornou a classificação Reembolsos, resumo, informações relevantes e encaminhamento sugerido ao Departamento Financeiro. |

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

## 5. Limitações e pendências da validação final

Durante a validação do nível avançado, o serviço institucional de LLM estava indisponível no ambiente Devel. Por esse motivo, não foi possível concluir a integração real nessa tentativa.

A aplicação, entretanto, iniciou corretamente, disponibilizou a interface e registrou a falha de comunicação por meio do mecanismo de logs implementado.

Também permanece necessária a validação da reprodutibilidade da entrega em ambiente limpo, seguindo as instruções documentadas no README, para verificar se outra pessoa consegue preparar o ambiente, configurar o acesso ao LLM e executar a aplicação sem auxílio.

A integração real deverá ser testada novamente quando o serviço institucional estiver disponível.

A publicação final da versão avançada deverá ser acompanhada da respectiva tag ou release `p0-avancado`.