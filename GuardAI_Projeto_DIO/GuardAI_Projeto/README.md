# GuardAI — Agente Inteligente para Cibersegurança e Análise de Vulnerabilidades

Projeto de especialização do DIO Agent como mentor de cibersegurança com foco em Application Security (AppSec).

## Objetivo

Orientar uma análise de vulnerabilidade de SQL Injection em um laboratório local, explicar o impacto, demonstrar a correção com consultas parametrizadas e registrar recomendações de desenvolvimento seguro.

## Conteúdo

- `AGENTS.md`: instruções gerais para o agente.
- `persona.md`: identidade, postura e limites do GuardAI.
- `skills/vulnerability-analysis/SKILL.md`: fluxo de análise de vulnerabilidades.
- `knowledge/security-basics.md`: fundamentos de segurança e SQL Injection.
- `lab/`: aplicação Flask local com uma rota de login vulnerável para demonstração e outra corrigida com consulta parametrizada.
- `evidencias/README.md`: orientação para adicionar capturas de tela reais da execução.

## Integração com o DIO Agent

Este pacote contém os arquivos de especialização e um laboratório didático. Copie os arquivos Markdown para os locais equivalentes do repositório-base DIO Agent, respeitando a estrutura e as convenções existentes nele. Não substitua arquivos originais sem antes conferir seu conteúdo.

Os nomes e caminhos dos arquivos de persona, instruções e skills podem variar conforme a versão do DIO Agent utilizada na aula. Ajuste os caminhos, se necessário, sem alterar o conteúdo conceitual.

## Executar o laboratório (Windows)

Abra o Prompt de Comando na pasta `lab` e execute:

```bat
py -m venv .venv
.venv\Scripts\activate
py -m pip install -r requirements.txt
py app.py
```

A aplicação ficará disponível em `http://127.0.0.1:5000`.

O banco SQLite e o usuário de demonstração são criados automaticamente. Credenciais normais:
- Usuário: `admin`
- Senha: `senha123`

## Demonstração

1. Acesse `http://127.0.0.1:5000/` e leia as instruções.
2. Teste a rota vulnerável em `/login-vulneravel`.
3. No campo usuário, use o valor de laboratório: `' OR '1'='1' -- `
4. Use qualquer senha. A rota vulnerável poderá autenticar indevidamente.
5. Repita o teste em `/login-seguro`. A consulta parametrizada deve tratar a entrada como dado e negar a autenticação.

Faça esses testes somente nesta aplicação local, criada para fins didáticos. Não utilize os exemplos contra sistemas de terceiros.

## Limitações

O laboratório é intencionalmente simples e não representa um sistema de autenticação pronto para produção. Não armazene senhas em texto puro em aplicações reais; utilize hash de senha apropriado, gerenciamento de sessão seguro, proteção CSRF, HTTPS, validação e monitoramento.

## Evidências

Adicione capturas de tela próprias em `evidencias/` mostrando:
- aplicação local em execução;
- resultado do teste na rota vulnerável;
- resultado do teste na rota segura;
- interação com o GuardAI analisando a falha e recomendando a correção.

Não inclua capturas simuladas ou resultados que não tenham sido executados.
