import pandas as pd
import matplotlib.pyplot as plt

# ==============================
#  Carregar dados
# ==============================
df = pd.read_csv("data/vendas.csv")

# ==============================
#  Tratamento de dados
# ==============================
df.dropna(inplace=True)
df["faturamento"] = df["quantidade"] * df["preco"]

# ==============================
#  Métricas principais
# ==============================
faturamento_total = df["faturamento"].sum()
ticket_medio = df["faturamento"].mean()
total_vendas = df["quantidade"].sum()

print("📊 RESUMO:")
print(f"Faturamento total: R$ {faturamento_total:.2f}")
print(f"Ticket médio: R$ {ticket_medio:.2f}")
print(f"Total de itens vendidos: {total_vendas}")

# ==============================
# O Produto mais vendido
# ==============================
mais_vendido = df.groupby("produto")["quantidade"].sum().sort_values(ascending=False)

print("\n🏆 Ranking de produtos:")
print(mais_vendido)

# ==============================
#  Vendas por data
# ==============================
df["data"] = pd.to_datetime(df["data"])
vendas_por_dia = df.groupby("data")["faturamento"].sum()

# ==============================
#  Gráficos
# ==============================

# Gráfico 1 - faturamento por produto
df.groupby("produto")["faturamento"].sum().plot(kind="bar")
plt.title("Faturamento por Produto")
plt.ylabel("R$")
plt.xticks(rotation=0)
plt.savefig("faturamento_produto.png")
plt.clf()

# Gráfico 2 - vendas por dia
vendas_por_dia.plot()
plt.title("Vendas ao longo do tempo")
plt.ylabel("R$")
plt.savefig("vendas_tempo.png")
plt.clf()

# ==============================
# 💾 Exportar resultados
# ==============================
df.to_csv("dados_tratados.csv", index=False)

print("\n✅ Análise concluída! Arquivos gerados.")