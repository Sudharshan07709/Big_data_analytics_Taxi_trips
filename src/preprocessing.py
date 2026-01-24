import pandas as pd

def data_preprocessing(df: pd.DataFrame) -> pd.DataFrame:
    """
    The function cleans-up attributes NYC Yellow Taxi data for analytics and SQL storage.
    :param df: Big data dataframe consisting of NYC taxi trip data
    :return: Cleaned up dataframe
    """


    # The unnamed: 0 is an artifact from the batch processing of csv when ignore_index= True
    if "Unnamed: 0" in df.columns:
        df=df.drop(columns=["Unnamed: 0"])



    # Duplicates removal
    df.drop_duplicates()
    # Formatting column names
    df=df.rename(columns={
        "VendorID": "vendor_id",
        "RatecodeID": "rate_code_id",
        "PULocationID":"pu_location_id",
        "DOLocationID": "do_location_id",
        "Airport_fee": "airport_fee_upper"
    })


    # formatting time stamps
    df["tpep_pickup_datetime"]=pd.to_datetime(df["tpep_pickup_datetime"],errors="coerce")
    df["tpep_dropoff_datetime"] = pd.to_datetime(df["tpep_dropoff_datetime"], errors="coerce")



    df.dropna(subset=["tpep_pickup_datetime","tpep_dropoff_datetime"])
    df["trip_duration_min"]= (df["tpep_dropoff_datetime"]-df["tpep_pickup_datetime"]).dt.total_seconds()/60


    df = df[(df["trip_duration_min"] > 1) & (df["trip_duration_min"] < 300)]
    df= df[(df["passenger_count"]>0)&(df["passenger_count"]<=6)]

    return df
 """
    monetary_columns = [
        "fare_amount", "extra", "mta_tax", "tip_amount",
        "tolls_amount", "improvement_surcharge",
        "total_amount", "congestion_surcharge",
        "airport_fee", "airport_fee_upper"
    ]
    for col in monetary_columns:
        if col in df.columns:
            df=df[df[col]>=0]

    df=df[df["trip_distance"]>0]


    df["store_and_fwd_flag"] = df["store_and_fwd_flag"].fillna("N")

    df=df.reset_index(drop=True)
"""
