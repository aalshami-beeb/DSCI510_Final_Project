# src/config.py


OUTPUT_FOLDER = "../Data/"  


# URLS
HOSPITAL_DATA_URL = "https://healthdata.gov/resource/anag-cw7u.csv?$limit=500000"

CENSUS_BASE_URL = "https://api.census.gov/data/2021/acs/acs5"
CENSUS_SUBJECT_URL = "https://api.census.gov/data/2021/acs/acs5/subject"

CDC_VACCINATION_URL = "https://data.cdc.gov/resource/8xkx-amqh.csv?$limit=5000000"

NYT_COVID_URL = "https://raw.githubusercontent.com/nytimes/covid-19-data/master/us-counties.csv"

#Time Frame for COVID Data 

START_DATE = "2020-11-01"
END_DATE = "2021-05-31"
