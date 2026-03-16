# cleardata

Script de limpeza de dados em Python usando pandas.

## O que faz
- Trata valores nulos preenchendo com média ou valor padrão
- Remove linhas duplicadas
- Elimina valores absurdos (idades negativas, vendas negativas)
- Valida formato de emails com expressão regular
- Salva o resultado limpo em um novo arquivo CSV

## Como usar
1. Coloque seu arquivo CSV na mesma pasta
2. Ajuste o nome do arquivo no script
3. Rode: python limpeza.py

## Tecnologias
- Python 3.14
- pandas
- re (expressões regulares)