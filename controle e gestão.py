import os
import re
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
file_vendas = os.path.join(BASE_DIR, "Controle de Vendas.xlsx")
file_estoque = os.path.join(BASE_DIR, "Controle do Esstoque.xlsx")


def limpar_moeda(valor):
    if pd.isna(valor):
        return 0.0
    if isinstance(valor, (int, float)):
        return float(valor)
    limpo = re.sub(r"[^0-9,\.]", "", str(valor)).replace(",", ".")
    return float(limpo) if limpo else 0.0


def carregar_dados():
    if not os.path.exists(file_vendas) or not os.path.exists(file_estoque):
        raise FileNotFoundError(
            "Planilhas 'Controle de Vendas.xlsx' ou 'Controle do Esstoque.xlsx' não encontradas."
        )

    dados_vendas = pd.read_excel(file_vendas, header=1)
    dados_estoque = pd.read_excel(file_estoque, header=1)

    dados_vendas.columns = [
        "ID_Venda", "ID_Produto", "Data_Venda", "Quantidade", "Preco_Praticado", "Regiao"
    ]
    dados_estoque.columns = [
        "ID_Produto", "Nome_Produto", "Data_Entrada", "Quantidade_Estoque", "Preco_Custo", "Preco_Sugerido"
    ]

    dados_vendas = dados_vendas.dropna(subset=["ID_Venda", "ID_Produto"]).copy()
    dados_estoque = dados_estoque.dropna(subset=["ID_Produto"]).copy()

    dados_vendas["ID_Produto"] = dados_vendas["ID_Produto"].astype(int).astype(str)
    dados_estoque["ID_Produto"] = dados_estoque["ID_Produto"].astype(int).astype(str)

    dados_vendas["Data_Venda"] = pd.to_datetime(dados_vendas["Data_Venda"], errors="coerce")
    dados_estoque["Data_Entrada"] = pd.to_datetime(dados_estoque["Data_Entrada"], errors="coerce")

    dados_vendas["Preco_Praticado"] = dados_vendas["Preco_Praticado"].apply(limpar_moeda)
    dados_estoque["Preco_Custo"] = dados_estoque["Preco_Custo"].apply(limpar_moeda)
    dados_estoque["Preco_Sugerido"] = dados_estoque["Preco_Sugerido"].apply(limpar_moeda)

    df = dados_vendas.merge(dados_estoque, on="ID_Produto", how="left")
    df["Receita"] = df["Quantidade"] * df["Preco_Praticado"]
    df["Lucro"] = df["Quantidade"] * (df["Preco_Praticado"] - df["Preco_Custo"])
    df["Dias_Ate_Venda"] = (df["Data_Venda"] - df["Data_Entrada"]).dt.days
    return df


def gerar_relatorio(df, opcoes):
    todas = "6" in opcoes
    if todas or "1" in opcoes:
        print(f"\n1) Quantidade total de unidades vendidas: {int(df['Quantidade'].sum())}")
        print(f"   Receita bruta total: R$ {df['Receita'].sum():,.2f}")
    if todas or "2" in opcoes:
        print(f"\n2) Lucro total obtido: R$ {df['Lucro'].sum():,.2f}")
    if todas or "3" in opcoes:
        print("\n3) Regiões que mais venderam (unidades):")
        print(df.groupby("Regiao")["Quantidade"].sum().sort_values(ascending=False).to_string())
    if todas or "4" in opcoes:
        print("\n4) Produtos mais vendidos (unidades):")
        print(df.groupby("Nome_Produto")["Quantidade"].sum().sort_values(ascending=False).to_string())
    if todas or "5" in opcoes:
        validos = df[df["Dias_Ate_Venda"] >= 0]["Dias_Ate_Venda"]
        media = validos.mean() if not validos.empty else 0
        print(f"\n5) Tempo médio entre entrada no estoque e venda: {media:.1f} dias")


if __name__ == "__main__":
    df_merged = carregar_dados()
    print("\nSelecione os relatórios desejados:")
    print("1 - Quantidade total de vendas e receita")
    print("2 - Lucro total obtido")
    print("3 - Regiões que mais venderam")
    print("4 - Produtos mais vendidos")
    print("5 - Tempo médio para a venda de um produto")
    print("6 - Todos os itens acima")
    escolha = input("\nDigite os números das opções desejadas (separados por vírgula): ").strip() or "6"
    opcoes_lista = [x.strip() for x in escolha.split(",")]
    gerar_relatorio(df_merged, opcoes_lista)
