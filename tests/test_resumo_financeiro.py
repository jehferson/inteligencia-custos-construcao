import pandas as pd
import pytest

from src.resumo_financeiro import calcular_resumo_financeiro


def test_calcular_resumo_financeiro():
    df_teste = pd.DataFrame({
        "Receita de serviços (R$)": [1000, 9000],
        "Resultado gerencial (R$)": [300, 900]
    })

    resumo = calcular_resumo_financeiro(df_teste)

    assert resumo["faturamento"] == 10000
    assert resumo["resultado"] == 1200
    assert resumo["custos"] == 8800
    assert resumo["margem"] == pytest.approx(12.0)