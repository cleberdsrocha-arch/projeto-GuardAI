# Laboratório local — SQL Injection

Este laboratório Flask contém duas rotas:
- `/login-vulneravel`: concatena entradas no SQL de propósito para demonstrar a falha.
- `/login-seguro`: utiliza parâmetros vinculados pelo SQLite.

## Execução no Windows

```bat
py -m venv .venv
.venv\Scripts\activate
py -m pip install -r requirements.txt
py app.py
```

Abra `http://127.0.0.1:5000`.

## Teste didático

Na rota vulnerável, informe como usuário:

```text
' OR '1'='1' -- 
```

Informe qualquer senha. Em seguida, repita na rota segura. A rota segura deve negar a autenticação porque a entrada é tratada como valor literal.

Também teste as credenciais válidas `admin` / `senha123` em ambas as rotas.

## Observação importante

A aplicação usa senha em texto puro exclusivamente para manter o exemplo pequeno e demonstrar SQL Injection. Isso não é adequado para produção. Sistemas reais devem armazenar hashes de senha com Argon2id, scrypt ou bcrypt e implementar controles adicionais de autenticação.
