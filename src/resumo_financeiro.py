def calcular_resumo_financeiro(df):

    faturamento = df["Receita de serviços (R$)"].sum()
    resultado = df["Resultado gerencial (R$)"].sum()

    if faturamento <= 0:
        raise ValueError(
            "O faturamento total deve ser maior que zero."
        )

    custos = faturamento - resultado
    margem = (resultado / faturamento) * 100

    return {
        "faturamento": faturamento,
        "resultado": resultado,
        "custos": custos,
        "margem": margem
    }