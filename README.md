# Análise de Vendas & Estoque — KPIs Comerciais a partir de Planilhas

> **Dashboard interativo ao vivo (GitHub Pages):** [https://hsgustavoo.github.io/analise-de-dados-em-planilha/](https://hsgustavoo.github.io/analise-de-dados-em-planilha/)

## Problema de Negócio
Pequenas operações comerciais mantêm vendas e estoque em planilhas separadas, sem visibilidade consolidada de receita, lucro líquido, margem por produto, regiões mais fortes e tempo de giro de estoque.

## Meu Papel (Definição de KPIs, Regras de Saneamento & Entrega)
- **Visão analítica e requisitos:** defini os 5 relatórios gerenciais essenciais e as regras de cruzamento entre `Controle de Vendas.xlsx` e `Controle do Esstoque.xlsx`.
- **Execução e validação:** estruturado em atividade acadêmica de ADS (UNILAVRAS) com apoio de IA na codificação em Python/Pandas e validação real dos indicadores.

## O que foi testado e corrigido
- **Correções críticas em `controle e gestão.py`:** ajustado `header=1` (linha de título nas planilhas), corrigida a ordem real das colunas (antes trocava `ID_Produto` com `Data_Venda` e impedia o cruzamento) e adicionada limpeza automática de valores monetários formatados como texto (`"RS 95,99"`). Script testado com sucesso sobre os dados reais (`61 unidades`, `R$ 11.197,26` de receita e `R$ 5.884,47` de lucro).
- **Dashboard no GitHub Pages:** `docs/index.html` exibe interativamente os números reais extraídos das duas planilhas com filtro por região.
