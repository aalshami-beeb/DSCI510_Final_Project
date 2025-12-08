Final Project – DSCI 510
Author: Abdulrahman Al-Shami


1. Introduction
---------------------------------------------------------
This project examines how different county-level characteristics in the United States relate to COVID-19 outcomes during late 2020 and early 2021.  
The main idea is to understand whether factors such as education level, poverty rate, unemployment rate, and hospital bed capacity were linked to differences in COVID-19 cases, deaths, and vaccination rates.

The entire project is built as a complete pipeline. The pipeline:
1. Downloads all datasets automatically.
2. Cleans each dataset and removes invalid or missing values.
3. Merges everything into a final master dataset.
4. Runs statistical tests and analysis.
5. Generates visualizations including regression plots, time-series plots, and a correlation heatmap.

Running one script (`main.py`) executes the entire workflow from start to finish.


2. Data Sources
---------------------------------------------------------
The project uses publicly available datasets:

- HealthData.gov: Hospital bed capacity data at the county level.
- US Census API (ACS): Socioeconomic variables such as income, unemployment, education level, and poverty.
- CDC COVID-19 Vaccination Data: County-level vaccination progress.
- New York Times COVID-19 Dataset: Cases and deaths by county.

All data is fetched automatically when the pipeline is run. No raw data is stored in the repository.


3. Analysis Performed
---------------------------------------------------------
The analysis is divided into two parts:  
A) Data Cleaning & Processing  
B) Statistical and Exploratory Analysis

A) Data Cleaning & Processing:
- Removing empty or invalid rows.
- Standardizing FIPS codes.
- Aggregating hospital data at the county level.
- Creating monthly COVID datasets.
- Converting vaccination data into monthly format.
- Combining all cleaned datasets into one final dataset.

B) Statistical and Exploratory Analysis:
- Correlation analysis between major variables.
- Linear regression for relationships such as:
  - Hospital beds vs. COVID cases, deaths, vaccination.
  - Poverty vs COVID outcomes.
  - Unemployment vs COVID outcomes.
  - Education levels vs COVID outcomes.
- Time-series plots for cases, deaths, and vaccination grouped by education level.
- ANOVA + Tukey HSD tests to compare differences between counties grouped by Bachelor’s education percentage.


4. Summary of the Results
---------------------------------------------------------
(This section can be updated as results evolve.)

Some early findings:
- Counties with higher Bachelor’s education levels tend to have higher vaccination rates.
- Higher poverty levels appear associated with more COVID cases and deaths.
- Hospital bed availability does not directly predict outcomes but relates to some vaccination differences.
- Education differences clearly appear in the vaccination timeline from December 2020 to May 2021.


5. How to Run the Project
---------------------------------------------------------
To reproduce the project and generate all outputs:

Step 1: Install necessary Python packages:
    pip install -r requirements.txt

Step 2: Move into the src folder:
    cd src

Step 3: Run the complete pipeline:
    python main.py

This command will:
- Download all datasets
- Clean and merge the data
- Create the final master dataset
- Generate all figures and analyses

All output files will appear in the Output folder.

No API keys are required for this project.


6. Folder Structure
---------------------------------------------------------
The project is organized as follows:

Final_project/
  README.md
  requirements.txt
  .gitignore
  doc/
      Progress report and presentation
  src/
      main.py
      config.py
      hospital_data_download.py
      socioeconomic_data_download.py
      vaccination_data_download.py
      covid_data_download.py
      process.py
      analyze.py
      visualization.py
      tests.py
  Data/   (empty)
  Output/ (results saved here)


7. Script Descriptions
---------------------------------------------------------
main.py:
    Runs the full project: download → clean → merge → analyze → visualize.

process.py:
    Contains all cleaning and merging functions for hospital, socioeconomic, vaccination, and COVID data.

analyze.py:
    Performs ANOVA and Tukey post-hoc tests.

visualization.py:
    Creates regression plots, time-series plots, and a correlation heatmap.

hospital_data_download.py, socioeconomic_data_download.py,
vaccination_data_download.py, covid_data_download.py:
    Fetch the raw data from each public source.

tests.py:
    Basic test to confirm that data loads correctly.
