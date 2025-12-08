import requests      # used to download data from the internet
import csv           # used to save CSV files
from config import (
    CENSUS_BASE_URL,
    CENSUS_SUBJECT_URL,
    OUTPUT_FOLDER
)


def get_table(url, variables):
    # make the part of the URL that lists the variables we want
    var_string = ",".join(variables)

    # full URL to ask the Census API for county-level data
    full_url = f"{url}?get=NAME,{var_string}&for=county:*"

    # download the data
    response = requests.get(full_url)
    data = response.json()     # API gives back a list (first row = headers)

    header = data[0]           # first row is the header names
    rows = data[1:]            # rest of the rows are the data

    name_i = header.index("NAME")
    state_i = header.index("state")
    county_i = header.index("county")
    var_idx = [header.index(v) for v in variables]

    out = {}                   # dictionary to store all counties

    for row in rows:
        fips_str = row[state_i] + row[county_i]

        try:
            fips = int(fips_str)
        except:
            continue

        values = []
        for idx in var_idx:
            try:
                values.append(float(row[idx]))
            except:
                values.append(None)

        out[fips] = [row[name_i]] + values

    return out


def download_socioeconomic_data():

    population = get_table(CENSUS_BASE_URL, ["B01003_001E"])
    education = get_table(CENSUS_SUBJECT_URL,
                          ["S1501_C02_014E", "S1501_C02_015E"])
    income = get_table(CENSUS_SUBJECT_URL, ["S1901_C01_012E"])
    poverty = get_table(CENSUS_SUBJECT_URL, ["S1701_C03_001E"])
    unemployment = get_table(CENSUS_SUBJECT_URL, ["S2301_C04_001E"])

    output_file = OUTPUT_FOLDER + "socioeconomic_Data.csv"

    with open(output_file, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)

        writer.writerow([
            "FIPS",
            "County_Name",
            "Population",
            "High_School_%",
            "Bachelor_%",
            "Median_Income",
            "Poverty_%",
            "Unemployment_%"
        ])

        for fips in sorted(population.keys()):   # <-- FIXED STABILITY
            county_name = population[fips][0].split(",")[0]
            pop_val = population[fips][1]

            hs_val = education.get(fips, [None, None, None])[1]
            bach_val = education.get(fips, [None, None, None])[2]
            inc_val = income.get(fips, [None, None])[1]
            pov_val = poverty.get(fips, [None, None])[1]
            un_val = unemployment.get(fips, [None, None])[1]

            writer.writerow([
                fips,
                county_name,
                pop_val,
                hs_val,
                bach_val,
                inc_val,
                pov_val,
                un_val
            ])

    return output_file
