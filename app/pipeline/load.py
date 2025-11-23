import pandas as pd

def carregar_dados_output(data_frame: pd.DataFrame, output_path: str, file_name: str) -> str:

    data_frame.to_excel(f'{output_path}/{file_name}.xlsx', index=False)

    return "Arquivo Salvo na pasta Data/Output"