import pandas as pd

"""
Loads a large CSV file in chunks and combines them into a single dataframe.

filepath: location od the csv file
chunk_size: number of rows per chunk read into the memory

:returns
dataframe

"""

def load_data_in_chunks(filepath: str,chunk_size: int=500_000):
    chunk_list=[]
    for chunks in pd.read_csv(filepath,chunksize=chunk_size):
        chunk_list.append(chunks)
    df=pd.concat(chunk_list,ignore_index=True)
    return df
