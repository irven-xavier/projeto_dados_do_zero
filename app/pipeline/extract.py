import os # manipular coisas do sistema
import glob # lib para listar arquivos
import pandas as pd
from typing import List

"""
Função para ler arquivos da pasta data/input e retornar uma lista de dataframes

args: input_path: str 
return: lista de dataframes 
"""

def extract_from_excel_input_files(path: str) -> List[pd.DataFrame]:

    all_files = glob.glob(os.path.join(path, "*.xlsx")) # lista todos os arquivos de um path que são xlsx

    data_frame_list = [] # lista vazia dos dataframe

    for file in all_files: # para cada xlsx na lista de arquivos no path

        data_frame_list.append(pd.read_excel(file)) # leia os xlsx e coloque-os dentro da lista vazia

    return data_frame_list