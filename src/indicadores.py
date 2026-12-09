def adicionar_custo_mao_obra(df):
    resultado = df.copy()

    colunas_custos = [
        "Custo proprietário (R$)",
        "Custo pedreiro (R$)",
        "Custo serventes (R$)"
    ]

    # Verificar valores ausentes
    if resultado[colunas_custos].isna().any().any():
        raise ValueError(
            "Existem custos de mão de obra não informados."
        )

    # Verificar custos negativos
    if (resultado[colunas_custos] < 0).any().any():
        raise ValueError(
            "Os custos de mão de obra não podem ser negativos."
        )

    # Calcular custo total
    resultado["Custo mão de obra (R$)"] = (
        resultado["Custo proprietário (R$)"]
        + resultado["Custo pedreiro (R$)"]
        + resultado["Custo serventes (R$)"]
    )

    return resultado
def adicionar_custo_medio_diario(df):
    resultado = df.copy()

    if resultado["Dias de execução"].isna().any():
        raise ValueError(
            "Existem obras com dias de execução não informados."
        )

    if (resultado["Dias de execução"] <= 0).any():
        raise ValueError(
            "Os dias de execução devem ser maiores que zero."
        )

    resultado["Custo médio diário MO (R$)"] = (
        resultado["Custo mão de obra (R$)"]
        / resultado["Dias de execução"]
    )

    return resultado
def preparar_indicadores(df):
    resultado = adicionar_custo_mao_obra(df)
    resultado = adicionar_custo_medio_diario(resultado)

    return resultado

