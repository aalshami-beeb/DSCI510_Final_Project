# main.py 

import os

from config import OUTPUT_FOLDER

from hospital_data_download import download_hospital_data
from socioeconomic_data_download import download_socioeconomic_data
from vaccination_data_download import download_vaccination_raw
from covid_data_download import download_covid_raw
from analyze import run_analysis
from visualization import run_visualizations

from process import (
    clean_hospital_data,
    clean_vaccination_data,
    clean_covid_data,
    create_master_dataset     
)

def main():
    print("STARTING PIPELINE")

    os.makedirs(OUTPUT_FOLDER, exist_ok=True)

    print("\n Downloading data")
    download_hospital_data()
    download_socioeconomic_data()
    download_vaccination_raw()
    download_covid_raw()

    print("\n Cleaning data")
    clean_hospital_data()
    clean_vaccination_data()
    clean_covid_data()

    print("\n Merging Data")
    create_master_dataset() 
    run_analysis()
    run_visualizations() 
       
    print("\n  PIPELINE COMPLETED ")

if __name__ == "__main__":
    main()
