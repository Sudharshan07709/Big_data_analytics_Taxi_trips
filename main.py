from src.preprocessing import data_preprocessing
from src.ingestion import load_data_in_chunks
def main() -> None:
    DATAFILE_PATH="data/raw/nyc_yellow_taxi_trip_records_from_Jan_to_Aug_2023.csv"
    DATABASE_PATH = "data/processed/taxi.db"
    TABLE_NAME = "taxi_trips"
    df= load_data_in_chunks(filepath=DATABASE_PATH)
    df_clean=data_preprocessing(df)
if __name__ == "__main__":
    main()