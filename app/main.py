from pipeline.extract import extract_from_excel_input_files
from pipeline.transform import concatenar_data_frames
from pipeline.load import carregar_dados_output

if __name__ == "__main__":

    data_frame_list = extract_from_excel_input_files('data/input')

    df_unificado = concatenar_data_frames(data_frame_list)

    carregar_dados_output(df_unificado, 'data/output', 'df_final')