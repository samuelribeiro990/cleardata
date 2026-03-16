import pandas as pd
import re

# 1. carregar
df = pd.read_csv("clientes.csv")

# 2. tratar nulos
df["idade"] = df["idade"].fillna(df["idade"].mean())
df["cidade"] = df["cidade"].fillna("Desconhecida")
df["nome"] = df["nome"].fillna("Sem nome")
df["email"] = df["email"].fillna("sem_email")

# 3. remover valores absurdos
df = df[df["idade"] >= 0]
df = df[df["vendas"] >= 0]

# 4. remover duplicatas
df = df.drop_duplicates()

# 5. validar emails
def email_valido(e):
    e = str(e).strip()
    return bool(re.match(r'^[\w.-]+@[\w.-]+\.\w+$', e))

df["email_ok"] = df["email"].apply(email_valido)

# 6. resultado final
print(df)
print("\nnulos restantes:")
print(df.isnull().sum())

# 7. Salvar
df.to_csv("cliente_limpos.csv", index=False)
print("arquivo salvo!")
