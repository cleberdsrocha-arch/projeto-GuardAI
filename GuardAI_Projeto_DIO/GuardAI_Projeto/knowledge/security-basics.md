# Base de Conhecimento — Fundamentos de Segurança

## Princípios essenciais
- **Confidencialidade:** acesso à informação somente por pessoas e processos autorizados.
- **Integridade:** proteção contra alteração indevida.
- **Disponibilidade:** manutenção do acesso aos serviços.
- **Menor privilégio:** conceder apenas as permissões necessárias.
- **Defesa em profundidade:** combinar controles preventivos, detectivos e corretivos.

## SQL Injection
SQL Injection é uma falha que pode ocorrer quando uma aplicação incorpora entrada não confiável diretamente em uma instrução SQL. Dependendo do contexto, um atacante pode alterar a lógica da consulta e comprometer dados ou controles de acesso.

### Causa comum
Construir instruções SQL por concatenação ou interpolação de texto com dados fornecidos pelo usuário.

### Prevenção
1. Utilizar consultas parametrizadas (prepared statements).
2. Evitar concatenar entradas em comandos SQL.
3. Aplicar privilégio mínimo à conta usada pela aplicação.
4. Não revelar detalhes internos do banco em mensagens de erro.
5. Validar entradas conforme regras de negócio, sem tratar validação como substituta da parametrização.
6. Registrar eventos relevantes sem armazenar senhas ou segredos.
7. Realizar revisão de código e testes de segurança autorizados.

## Consultas parametrizadas
Parâmetros separam a estrutura da instrução SQL dos valores fornecidos pelo usuário. Assim, o banco trata os valores como dados, não como parte da sintaxe SQL.

Exemplo SQLite:
```python
cursor.execute(
    "SELECT id FROM users WHERE username = ?",
    (username,)
)
```

## Autenticação e senhas
- Nunca armazenar senhas em texto puro em aplicações reais.
- Utilizar algoritmos próprios para hash de senha, como Argon2id, scrypt ou bcrypt, com parâmetros adequados.
- Usar sessões seguras, HTTPS e proteção contra CSRF quando aplicável.
- Aplicar limitação de tentativas e monitoramento de eventos de autenticação.

## Referências para estudo
- OWASP Top 10: https://owasp.org/www-project-top-ten/
- OWASP SQL Injection Prevention Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html
- Python sqlite3: https://docs.python.org/3/library/sqlite3.html
