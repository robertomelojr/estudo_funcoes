import pandas as pd 
import os
import glob

# Uma função de extract que le e consolida os jsons 

def extrair_dados_e_consolidar(path : str) -> pd.DataFrame:
    arquivos_json = glob.glob(os.path.join(path,'*.json'))
    df_list =[pd.read_json(arquivo) for arquivo in arquivos_json]
    df_total = pd.concat(df_list , ignore_index= True)
    return df_total

# uma função que transforma

def  calcular_kpi_de_total_de_vendas(df: pd.DataFrame) -> pd.DataFrame:
    df["Total"] = df["Quantidade"]*df["Venda"]
    return df

# uma funçõa que da load em csv ou parqueat


def carregar_dados(df: pd.DataFrame, formato_saida: list):
    """
    Parâmetro que vai ser ou "csv" ou "parquet" ou "os dois"
    """

    formato_saida_tratado = [item.lower() for item in formato_saida]
    for formato in formato_saida_tratado:
        if formato == "csv":
            df.to_csv("dados.csv", index= False)
        if formato == "parquet":
            df.to_parquet("dados.parquet", index= False)


#####

def pipeline_calcular_kpi_de_vendas_consolidado(pasta : str, formato_de_saida :list):

    pasta_argumento : str = "data"
    data_frame = extrair_dados_e_consolidar(pasta)
    data_frame_calculado = calcular_kpi_de_total_de_vendas(data_frame)
    carregar_dados(data_frame_calculado, formato_de_saida)