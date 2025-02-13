import pandas as pd
import os

# Definir nomes dos arquivos
file_vendas = "Controle de Vendas.xlsx"
file_estoque = "Controle do Esstoque.xlsx"

# Verificar se os arquivos existem antes de continuar
if not os.path.exists(file_vendas) or not os.path.exists(file_estoque):
    print("❌ Erro: Um ou ambos os arquivos não foram encontrados. Verifique os nomes e tente novamente.")
    exit()

# Exibir menu de seleção
print("\nSelecione os relatórios desejados:")
print("1 - Quantidade total de vendas")
print("2 - Lucro total obtido")
print("3 - Regiões que mais venderam")
print("4 - Produtos mais vendidos")
print("5 - Tempo médio para a venda de um produto")
print("6 - Todos os itens acima")

opcoes = input("\nDigite os números das opções desejadas (separados por vírgula): ")

# Ler os arquivos após a verificação
dados_vendas = pd.read_excel(file_vendas)
dados_estoque = pd.read_excel(file_estoque)

# Ajustar nomes das colunas
dados_vendas.columns = ["ID_Venda", "Data_Venda", "ID_Produto", "Quantidade", "Preco_Praticado", "Regiao"]
dados_estoque.columns = ["ID_Produto", "Nome_Produto", "Quantidade_Estoque", "Data_Entrada", "Preco_Custo", "Preco_Sugerido"]

# Converter colunas para evitar erro no merge
dados_vendas["ID_Produto"] = dados_vendas["ID_Produto"].astype(str)
dados_estoque["ID_Produto"] = dados_estoque["ID_Produto"].astype(str)

# Converter datas corretamente especificando o formato
formato_data = "%d/%m/%Y"  # Ajuste o formato conforme necessário

dados_vendas["Data_Venda"] = pd.to_datetime(dados_vendas["Data_Venda"], format=formato_data, errors="coerce")
dados_estoque["Data_Entrada"] = pd.to_datetime(dados_estoque["Data_Entrada"], format=formato_data, errors="coerce")

# Converter números
dados_vendas["Quantidade"] = pd.to_numeric(dados_vendas["Quantidade"], errors="coerce")
dados_vendas["Preco_Praticado"] = pd.to_numeric(dados_vendas["Preco_Praticado"], errors="coerce")
dados_estoque["Preco_Custo"] = pd.to_numeric(dados_estoque["Preco_Custo"], errors="coerce")

# Unir as planilhas
dados_vendas = dados_vendas.merge(dados_estoque, on="ID_Produto", how="left")

# Ajuste para evitar FutureWarning ao preencher valores nulos
dados_vendas.loc[:, "Preco_Custo"] = dados_vendas["Preco_Custo"].fillna(0)

# Criar relatório
relatorio = {}

# 1. Quantidade total de vendas
if "1" in opcoes or "6" in opcoes:
    total_vendas = dados_vendas["Quantidade"].sum()
    print(f"\n📌 Quantidade total de vendas: {total_vendas:.0f}")
    relatorio["Quantidade Total de Vendas"] = total_vendas

# 2. Lucro total obtido
if "2" in opcoes or "6" in opcoes:
    dados_vendas["Lucro"] = (dados_vendas["Preco_Praticado"] - dados_vendas["Preco_Custo"]) * dados_vendas["Quantidade"]
    lucro_total = dados_vendas["Lucro"].sum()
    print(f"\n💰 Lucro total obtido: R${lucro_total:,.2f}")
    relatorio["Lucro Total"] = f"R${lucro_total:,.2f}"

# 3. Regiões que mais venderam
if "3" in opcoes or "6" in opcoes:
    vendas_por_regiao = dados_vendas.groupby("Regiao")["Quantidade"].sum().sort_values(ascending=False)
    print("\n📍 Regiões que mais venderam:")
    for regiao, quantidade in vendas_por_regiao.items():
        print(f"  {regiao}: {quantidade:.0f}")
    relatorio["Regiões que mais venderam"] = vendas_por_regiao.to_dict()

# 4. Produtos mais vendidos
if "4" in opcoes or "6" in opcoes:
    produtos_mais_vendidos = dados_vendas.groupby("Nome_Produto")["Quantidade"].sum().sort_values(ascending=False)
    print("\n🛍️ Produtos mais vendidos:")
    for produto, quantidade in produtos_mais_vendidos.head(5).items():
        print(f"  {produto}: {quantidade:.0f}")
    relatorio["Produtos mais vendidos"] = produtos_mais_vendidos.head(5).to_dict()

# 5. Tempo médio para a venda de um produto
if "5" in opcoes or "6" in opcoes:
    dados_vendas["Tempo_Venda"] = (dados_vendas["Data_Venda"] - dados_vendas["Data_Entrada"]).dt.days
    tempo_medio_venda = dados_vendas["Tempo_Venda"].mean()
    if pd.notna(tempo_medio_venda):
        print(f"\n⏳ Tempo médio para a venda de um produto: {tempo_medio_venda:.2f} dias")
        relatorio["Tempo Médio para Venda"] = f"{tempo_medio_venda:.2f} dias"
    else:
        print("\n⏳ Tempo médio para a venda de um produto: Dados insuficientes para calcular.")
        relatorio["Tempo Médio para Venda"] = "Dados insuficientes"

# Gerar relatório Excel
if relatorio:
    df_relatorio = pd.DataFrame(list(relatorio.items()), columns=["Métrica", "Valor"])
    df_relatorio.to_excel("Relatorio_Final.xlsx", index=False)
    print("\n📂 Relatório salvo como 'Relatorio_Final.xlsx'.")
else:
    print("\n⚠️ Nenhuma métrica selecionada. Nenhum relatório foi gerado.")

