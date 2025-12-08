# tests.py


import os
from config import OUTPUT_FOLDER

# import download functions
from src.hospital_data_download import download_hospital_data
from src.vaccination_data_download import download_vaccination_raw
from src.covid_data_download import download_covid_raw
from src.socioeconomic_data_download import download_socioeconomic_data


def test_hospital_download():
    path = download_hospital_data()
    assert os.path.exists(path), "Hospital raw data file was NOT created."


def test_vaccination_download():
    path = download_vaccination_raw()
    assert os.path.exists(path), "Vaccination raw data file was NOT created."


def test_covid_download():
    path = download_covid_raw()
    assert os.path.exists(path), "COVID raw data file was NOT created."


def test_socioeconomic_download():
    path = download_socioeconomic_data()
    # socioeconomic function returns merged file path
    assert os.path.exists(path), "Socioeconomic merged file was NOT created."


print(" All tests ran")
