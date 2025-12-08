# src/hospital_data_download.py

import requests
from config import HOSPITAL_DATA_URL, OUTPUT_FOLDER



def download_hospital_data():

    response = requests.get(HOSPITAL_DATA_URL)
    

    
    file_path = OUTPUT_FOLDER + "hospital_raw_data.csv" #save the raw hospital CSV

    
    with open(file_path, "w", encoding="utf-8") as f:     # Write the downloaded text (CSV format) into the file
        f.write(response.text)

    
    return file_path
