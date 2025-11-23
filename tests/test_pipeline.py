import pandas as pd
from app.pipeline.transform import concatenar_data_frames

df_1 = pd.DataFrame({'col_1':[1,2], 'col_2':[3,4]})
df_2 = pd.DataFrame({'col_1':[5,6], 'col_2':[7,8]})

def test_concatenar_dfs():

    data_frame_list = [df_1, df_2]

    arrange = pd.concat(data_frame_list, ignore_index=True)

    act = concatenar_data_frames(data_frame_list)

    assert arrange.equals(act)