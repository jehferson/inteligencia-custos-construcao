
# Inteligência de Custos e Lucratividade na Construção Civil

## Sobre o projeto

Projeto de Análise de Dados aplicado à análise de custos, faturamento e rentabilidade de obras da construção civil.

O objetivo é transformar registros financeiros em
indicadores que auxiliem decisões de gestão.

## Problema de negócio

Como identificar obras com baixa rentabilidade,
prejuízos e oportunidades de melhoria financeira?

## Tecnologias utilizadas

- Python
- Pandas
- Matplotlib
- OpenPyXL
- Pytest

## Principais resultados

Análise exploratória de 10 obras fictícias:

- Faturamento total: R$ 61.800,00
- Custos gerenciais: R$ 54.100,00
- Resultado gerencial: R$ 7.700,00
- Margem gerencial global: 12,46%
- Obras com resultado negativo: 2
- Obras que atingiram a meta de 25%: 2

O resultado gerencial considera a remuneração do
proprietário como parte dos custos.

**Todos os dados desta versão são fictícios e
utilizados exclusivamente para demonstração.**

## Dashboard executivo

![Dashboard demonstrativo](reports_demo/dashboard_demo.png)

## Qualidade do código

O projeto utiliza funções reutilizáveis, validação
de dados e testes automatizados com Pytest.

## Limitações

A análise utiliza uma amostra de 10 obras e possui
caráter exploratório. Os resultados não representam
necessariamente o desempenho futuro da empresa.

## Privacidade dos dados

As planilhas originais contêm dados privados e
não estão disponíveis publicamente.



## Como executar o projeto

Este projeto utiliza dados 100% fictícios para demonstração.

### 1. Criar o ambiente virtual

No terminal do Windows (PowerShell):

```powershell
python -m venv .venv
```

### 2. Instalar as dependências

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 3. Gerar a base demonstrativa

```powershell
.\.venv\Scripts\python.exe gerar_base_demo.py
```

### 4. Gerar o dashboard executivo

```powershell
.\.venv\Scripts\python.exe gerar_dashboard_demo.py
```

O dashboard será salvo em:

`reports_demo/dashboard_demo.png`

### 5. Executar os testes automatizados

```powershell
.\.venv\Scripts\python.exe -m pytest -v
```
