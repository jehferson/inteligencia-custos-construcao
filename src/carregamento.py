from pathlib import Path
import pandas as pd

def carregar_base_tratada():
    pasta_projeto = Path(__file__).resolve().parent.parent

    caminho = pasta_projeto / "data" / "base_10_obras_tratada.xlsx"

    df = pd.read_excel(caminho)

    return df

def carregar_base_demo():
    pasta_projeto = Path(__file__).resolve().parent.parent

    caminho = pasta_projeto / "data_demo" / "base_demo.csv"

    df = pd.read_csv(caminho, encoding="utf-8-sig")

    return df