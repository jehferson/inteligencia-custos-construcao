# Gerar dados fictícios para o portfólio

from pathlib import Path
import pandas as pd

# Dados inteiramente inventados
obras = [
    ["DEMO-001", 4200, 1050, 400, 200, 1200, 300, 3],
    ["DEMO-002", 5800, 1750, 800, 300, 1600, 600, 5],
    ["DEMO-003", 3500, 1050, 0, 300, 1250, 350, 3],
    ["DEMO-004", 7600, 2100, 1200, 600, 2800, 550, 6],
    ["DEMO-005", 9800, 2450, 1400, 700, 3000, 1000, 7],
    ["DEMO-006", 6200, 1400, 1000, 400, 1950, 500, 4],
    ["DEMO-007", 3300, 1050, 400, 200, 1350, 450, 3],
    ["DEMO-008", 4800, 700, 600, 200, 1350, 450, 2],
    ["DEMO-009", 11200, 2800, 1400, 800, 3650, 900, 8],
    ["DEMO-010", 5400, 1750, 800, 400, 1900, 750, 5],
]

colunas = [
    "ID obra",
    "Receita de serviços (R$)",
    "Custo proprietário (R$)",
    "Custo pedreiro (R$)",
    "Custo serventes (R$)",
    "Custo materiais (R$)",
    "Outros custos (R$)",
    "Dias de execução"
]

df = pd.DataFrame(obras, columns=colunas)

colunas_custos = [
    "Custo proprietário (R$)",
    "Custo pedreiro (R$)",
    "Custo serventes (R$)",
    "Custo materiais (R$)",
    "Outros custos (R$)"
]

df["Custo total gerencial (R$)"] = df[colunas_custos].sum(axis=1)

df["Resultado gerencial (R$)"] = (
    df["Receita de serviços (R$)"]
    - df["Custo total gerencial (R$)"]
)

df["Margem gerencial (%)"] = (
    df["Resultado gerencial (R$)"]
    / df["Receita de serviços (R$)"]
)

caminho = Path(__file__).resolve().parent / "data_demo" / "base_demo.csv"

df.to_csv(caminho, index=False, encoding="utf-8-sig")

print("Base demonstrativa criada com sucesso!")
print(f"Quantidade de obras: {len(df)}")
print(f"Arquivo: {caminho}")