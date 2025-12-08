Final Project – DSCI 510
Author: Abdulrahman Al-Shami


Overview
---------------------------------------
This project explores how hospital capacity, vaccination rates, and 
socioeconomic factors relate to COVID-19 outcomes in U.S. counties 
between December 2020 and May 2021.

The project creates a complete automated pipeline that:
1. Downloads all datasets from public APIs
2. Cleans and processes each dataset
3. Merges everything into one final dataset
4. Runs statistical analysis (ANOVA + Tukey tests)
5. Generates visualizations (regression plots, time series, heatmaps)

Running one script (main.py) performs the entire workflow.



How to Run the Project
---------------------------------------

1. Install the required packages:
   pip install -r requirements.txt

2. Move into the src folder:
   cd src

3. Run the pipeline:
   python main.py

This will:
- Download data
- Clean and merge datasets
- Create the master dataset
- Run analysis and plots

All files produced during the run are saved inside the Data/ folder.



Folder Structure
---------------------------------------

Final_project/
│
├── README.md or README.txt
├── requirements.txt
├── .gitignore
│
├── docs/
│   ├── Abdulrahman_AlShami_progress_report.pdf
│   └── Abdulrahman_AlShami_presentation.pdf
│
├── src/
│   ├── main.py
│   ├── config.py
│   ├── hospital_data_download.py
│   ├── socioeconomic_data_download.py
│   ├── vaccination_data_download.py
│   ├── covid_data_download.py
│   ├── process.py
│   ├── analyze.py
│   ├── visualization.py
│   └── tests.py
│
├── data/     (empty)
└── Output/   (empty)


Script Descriptions
---------------------------------------

main.py  
    Runs the entire pipeline from start to finish.

process.py  
    Cleans hospital, vaccination, socioeconomic, and COVID data.
    Merges them into a single master dataset.

analyze.py  
    Performs statistical analysis, including ANOVA and Tukey tests.

visualization.py  
    Generates regression plots, time-series plots, and a correlation heatmap.

hospital_data_download.py  
socioeconomic_data_download.py  
vaccination_data_download.py  
covid_data_download.py  
    Download raw datasets from APIs.

tests.py  
    Contains a simple test to verify data loading.



Data Sources
---------------------------------------

- HealthData.gov (hospital beds)
- U.S. Census Bureau API (ACS socioeconomic data)
- CDC COVID-19 Vaccination Data
- New York Times COVID-19 dataset

All data is downloaded automatically during runtime.






