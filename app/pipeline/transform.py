import pandas as pd
from typing import List

"""

funçao para concatenar os dataframes extraídos

"""

def concatenar_data_frames(data_frame_list: List[pd.DataFrame]) -> pd.DataFrame:

    return pd.concat(data_frame_list, ignore_index=True)