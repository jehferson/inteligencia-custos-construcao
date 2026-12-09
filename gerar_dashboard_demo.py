
# DASHBOARD EXECUTIVO - BASE DEMONSTRATIVA
# Projeto: Inteligência de Custos na Construção Civil
# Dados 100% fictícios para portfólio

from pathlib import Path
import matplotlib.pyplot as plt

from src.carregamento import carregar_base_demo
from src.indicadores import preparar_indicadores
from src.resumo_financeiro import calcular_resumo_financeiro


# Função para formatar valores em reais
def moeda_br(valor):
    return (
        f"R$ {valor:,.2f}"
        .replace(",", "X")
        .replace(".", ",")
        .replace("X", ".")
    )


# 1. Carregamento e preparação dos dados fictícios
df = preparar_indicadores(carregar_base_demo())

# 2. Indicadores financeiros
resumo = calcular_resumo_financeiro(df)

margem_br = f"{resumo['margem']:.2f}".replace(".", ",")

# 3. Margens individuais das obras
margens = df["Margem gerencial (%)"] * 100
nomes = df["ID obra"]

# 4. Classificação por rentabilidade
cores = []

for margem in margens:
    if margem < 0:
        cores.append("red")
    elif margem < 25:
        cores.append("orange")
    else:
        cores.append("green")


# 5. Criar o dashboard
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 7))

fig.suptitle(
    "Dashboard Executivo | Construção Civil",
    fontsize=17,
    fontweight="bold",
    y=0.97
)

# Indicadores no topo
fig.text(
    0.5, 0.89,
    f"Faturamento: {moeda_br(resumo['faturamento'])}  |  "
    f"Resultado: {moeda_br(resumo['resultado'])}  |  "
    f"Margem: {margem_br}%",
    ha="center",
    fontsize=12
)


# GRÁFICO 1 - Composição do faturamento
ax1.barh(
    ["Total"],
    [resumo["custos"]],
    label="Custos gerenciais"
)

ax1.barh(
    ["Total"],
    [resumo["resultado"]],
    left=[resumo["custos"]],
    label="Resultado gerencial"
)

ax1.set_title("Composição do faturamento")
ax1.set_xlabel("Valor em reais (R$)")
ax1.legend()


# GRÁFICO 2 - Margem por obra
barras = ax2.barh(
    nomes,
    margens,
    color=cores
)

# Meta de rentabilidade
ax2.axvline(
    25,
    color="black",
    linestyle="--",
    label="Meta de 25%"
)

# Linha que separa lucro de prejuízo
ax2.axvline(0, color="gray")

# Porcentagens nas barras
ax2.bar_label(
    barras,
    labels=[
        f"{valor:.1f}%".replace(".", ",")
        for valor in margens
    ],
    padding=4,
    fontsize=9
)

ax2.margins(x=0.18)
ax2.set_title("Margem gerencial por obra")
ax2.set_xlabel("Margem (%)")
ax2.legend()


# Identificação dos dados fictícios
fig.text(
    0.5, 0.03,
    "DADOS 100% FICTÍCIOS - EXCLUSIVAMENTE PARA DEMONSTRAÇÃO",
    ha="center",
    fontsize=10,
    fontweight="bold"
)

fig.tight_layout(rect=[0, 0.07, 1, 0.83])


# 6. Salvar o dashboard em pasta pública
pasta_projeto = Path(__file__).resolve().parent
pasta_reports = pasta_projeto / "reports_demo"

pasta_reports.mkdir(exist_ok=True)

caminho_dashboard = pasta_reports / "dashboard_demo.png"

fig.savefig(
    caminho_dashboard,
    dpi=200,
    bbox_inches="tight"
)

print("Dashboard demonstrativo criado com sucesso!")
print(f"Arquivo: {caminho_dashboard}")

plt.show()
