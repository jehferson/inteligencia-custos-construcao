import pytest

import pandas as pd
from src.indicadores import preparar_indicadores


def test_preparar_indicadores():

    # Dados fictícios para testar os cálculos
    df_teste = pd.DataFrame({
        "Custo proprietário (R$)": [700],
        "Custo pedreiro (R$)": [400],
        "Custo serventes (R$)": [200],
        "Dias de execução": [2]
    })

    # Executa nosso pipeline
    resultado = preparar_indicadores(df_teste)

    # Verifica os resultados esperados
    assert resultado.loc[0, "Custo mão de obra (R$)"] == 1300
    assert resultado.loc[0, "Custo médio diário MO (R$)"] == 650

    # Confirma que o DataFrame original foi preservado
    assert "Custo mão de obra (R$)" not in df_teste.columns

def test_rejeita_dias_zero():
    df_teste = pd.DataFrame({
        "Custo proprietário (R$)": [700],
        "Custo pedreiro (R$)": [400],
        "Custo serventes (R$)": [200],
        "Dias de execução": [0]
    })

    with pytest.raises(ValueError):
        preparar_indicadores(df_teste)

def test_rejeita_dias_negativos():
    df_teste = pd.DataFrame({
        "Custo proprietário (R$)": [700, 1050],
        "Custo pedreiro (R$)": [400, 600],
        "Custo serventes (R$)": [200, 300],
        "Dias de execução": [5, -3]
    })

    with pytest.raises(ValueError):
        preparar_indicadores(df_teste)

def test_rejeita_dias_ausentes():
    df_teste = pd.DataFrame({
        "Custo proprietário (R$)": [700, 1050],
        "Custo pedreiro (R$)": [400, 600],
        "Custo serventes (R$)": [200, 300],
        "Dias de execução": [5, None]
    })

    with pytest.raises(ValueError):
        preparar_indicadores(df_teste)

def test_rejeita_custo_negativo():
    df_teste = pd.DataFrame({
        "Custo proprietário (R$)": [700],
        "Custo pedreiro (R$)": [-400],
        "Custo serventes (R$)": [200],
        "Dias de execução": [2]
    })

    with pytest.raises(ValueError):
        preparar_indicadores(df_teste)

def test_rejeita_custo_ausente():
    df_teste = pd.DataFrame({
        "Custo proprietário (R$)": [700],
        "Custo pedreiro (R$)": [None],
        "Custo serventes (R$)": [200],
        "Dias de execução": [2]
    })

    with pytest.raises(ValueError):
        preparar_indicadores(df_teste)
        
