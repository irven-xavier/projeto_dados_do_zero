from pipeline.extract import extract_from_excel_input_files

data_frame_list = extract_from_excel_input_files('data/input')

print(data_frame_list)