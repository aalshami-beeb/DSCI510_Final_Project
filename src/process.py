import pandas as pd
import csv
from config import OUTPUT_FOLDER

def clean_hospital_data():

    
    # 1. Load the raw file

    raw_file = OUTPUT_FOLDER + "hospital_raw_data.csv"

    data = []
    with open(raw_file, "r", encoding="utf-8") as f:
        reader = csv.reader(f)
        header = next(reader)  # skip header row

        # keep only rows that are not empty
        for row in reader:
            if any(cell.strip() for cell in row):
                data.append(row)

    
    # 2. Extract needed columns:
    #    col2 = state
    #    col3 = facility/category
    #    fips = county FIPS
    #    beds = bed count
 
    cleaned = []
    for row in data:
        try:
            col2 = row[2].strip()
            col3 = row[3].strip()
            fips = row[9].strip()
            beds = row[11].strip()

            # skip rows with any missing value
            if not (col2 and col3 and fips and beds):
                continue

            beds_value = float(beds)

            # ignore negative values
            if beds_value < 0:
                continue

            cleaned.append([col2, col3, fips, beds_value])

        except:
            # skip any row that fails conversion
            pass

    
    # 3. FIRST GROUPING: Grouping replicated hospitals
    #    group by col3 (facility type) → average beds
   
    group1 = {}

    for col2, col3, fips, beds in cleaned:
        if col3 not in group1:
            group1[col3] = {
                "col2": col2,
                "fips_list": [],
                "beds": []
            }
        group1[col3]["fips_list"].append(fips)
        group1[col3]["beds"].append(beds)

    # convert group1 dictionary into a list
    group1_table = []
    for col3, info in group1.items():
        col2_value = info["col2"]
        fips_value = info["fips_list"][0]          # take first FIPS (same group)
        avg_beds = sum(info["beds"]) / len(info["beds"])
        group1_table.append([col2_value, col3, fips_value, avg_beds])


    # 4. SECOND GROUPING:grouping each county
    #    group by FIPS → sum of averaged beds
 
    group2 = {}

    for col2, col3, fips, avg_beds in group1_table:
        if fips not in group2:
            group2[fips] = {
                "col2": col2,
                "sum_beds": 0
            }

        group2[fips]["sum_beds"] += avg_beds


    # 5. Save final clean CSV
  
    output_file = OUTPUT_FOLDER + "hospital_clean_data.csv"

    with open(output_file, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["State", "FIPS", "sum_of_avg_beds"])

        for fips, info in group2.items():
            writer.writerow([
                info["col2"],
                fips,
                round(info["sum_beds"], 2)
            ])

    
    return output_file










def clean_vaccination_data():
   


    # load the raw file downloaded earlier
    raw_file = OUTPUT_FOLDER + "vaccination_raw_data.csv"
    vax = pd.read_csv(raw_file, parse_dates=['date'], dtype={'fips': str})

    # rename columns for clarity
    vax = vax.rename(columns={
        'recip_county': 'county',
        'recip_state': 'state',
        'series_complete_pop_pct': 'vaccination_rate'
    })

    # remove missing fips values
    vax = vax.dropna(subset=['fips'])
    vax['fips'] = vax['fips'].astype(str).str.zfill(5)

    # convert vaccination rate to numeric
    vax['vaccination_rate'] = pd.to_numeric(vax['vaccination_rate'], errors='coerce')

    # add month column (YYYY-MM)
    vax['month'] = vax['date'].dt.to_period('M').astype(str)

    # sort so "last" truly retrieves the last vaccination record per month
    vax = vax.sort_values(["fips", "month", "date"])

    # get last vaccination rate for each month & county
    monthly_last = (
        vax.groupby(['fips', 'state', 'county', 'month'], as_index=False)
           .agg(last_vaccination_rate=('vaccination_rate', 'last'))
    )

    # pivot so each month becomes its own column
    vax_wide = monthly_last.pivot_table(
        index=['fips', 'state', 'county'],
        columns='month',
        values='last_vaccination_rate',
        aggfunc='last'
    ).reset_index()

    # rename columns for clarity
    rename_map = {
        "2020-12": "vax_2020_12",
        "2021-01": "vax_2021_01",
        "2021-02": "vax_2021_02",
        "2021-03": "vax_2021_03",
        "2021-04": "vax_2021_04",
        "2021-05": "vax_2021_05",
    }
    vax_wide = vax_wide.rename(columns=rename_map)

    # remove counties with all zeros for these 5 months
    zero_mask = (vax_wide[["vax_2021_01", "vax_2021_02", "vax_2021_03",
                            "vax_2021_04", "vax_2021_05"]] == 0).all(axis=1)
    vax_wide = vax_wide[~zero_mask]

    # save final clean dataset
    output_file = OUTPUT_FOLDER + "vaccination_monthly_data.csv"
    vax_wide.to_csv(output_file, index=False)


    return output_file





def clean_covid_data(): #cleaning covid data


    # load raw file
    raw_file = OUTPUT_FOLDER + "covid_raw_data.csv"
    df = pd.read_csv(raw_file, parse_dates=['date'], dtype={'fips': str})

    # sort so "last" works correctly
    df = df.sort_values(['state','county','date'])

    # create year-month column
    df['month'] = df['date'].dt.to_period('M').astype(str)

    # extract end-of-month cumulative values
    end_month = (
        df.groupby(['state','county','month'], as_index=False)
          .agg(
              end_cases=('cases','last'),
              end_deaths=('deaths','last'),
              fips=('fips', lambda s: s.mode().iat[0] if not s.mode().empty else None)
          )
    )

    # compute monthly new cases and deaths
    end_month = end_month.sort_values(['state','county','month'])

    end_month['monthly_cases'] = (
        end_month.groupby(['state','county'])['end_cases']
                 .diff()
                 .fillna(0)
    )

    end_month['monthly_deaths'] = (
        end_month.groupby(['state','county'])['end_deaths']
                 .diff()
                 .fillna(0)
    )

    # keep only Dec 2020 → May 2021
    target_months = ["2020-12","2021-01","2021-02","2021-03","2021-04","2021-05"]
    end_month = end_month[end_month['month'].isin(target_months)]

    # pivot: cases
    wide_cases = end_month.pivot_table(
        index=['fips','state','county'],
        columns='month',
        values='monthly_cases'
    )

    # pivot: deaths
    wide_deaths = end_month.pivot_table(
        index=['fips','state','county'],
        columns='month',
        values='monthly_deaths'
    )

    # rename columns
    wide_cases = wide_cases.rename(columns={m: f"cases_{m.replace('-', '_')}" for m in target_months})
    wide_deaths = wide_deaths.rename(columns={m: f"deaths_{m.replace('-', '_')}" for m in target_months})

    # merge
    wide = wide_cases.join(wide_deaths).reset_index()

    # save final dataset
    output_file = OUTPUT_FOLDER + "covid_monthly_data.csv"
    wide.to_csv(output_file, index=False)

 
    return output_file






def create_master_dataset(): #merge data 


    
    # 1. Read all cleaned datasets
    
    hosp = pd.read_csv(OUTPUT_FOLDER + "hospital_clean_data.csv", dtype={'FIPS': str})
    socio = pd.read_csv(OUTPUT_FOLDER + "socioeconomic_Data.csv", dtype={'FIPS': str})
    vax = pd.read_csv(OUTPUT_FOLDER + "vaccination_monthly_data.csv", dtype={'fips': str})
    covid = pd.read_csv(OUTPUT_FOLDER + "covid_monthly_data.csv", dtype={'fips': str})

    # Ensure FIPS formatting
    hosp["FIPS"] = hosp["FIPS"].astype(str).str.zfill(5)
    socio["FIPS"] = socio["FIPS"].astype(str).str.zfill(5)
    vax["fips"] = vax["fips"].astype(str).str.zfill(5)
    covid["fips"] = covid["fips"].astype(str).str.zfill(5)

    
    # 2. Merge Hospital + Socioeconomic Data
   
    df = hosp.merge(socio, on="FIPS", how="left")

    # hospital_clean.csv column name already: sum_of_avg_beds
    df.rename(columns={"sum_of_avg_beds": "total_beds"}, inplace=True)

    # Compute beds per 100k
    df["beds_per_100k"] = (df["total_beds"] / df["Population"]) * 100000
    df["beds_per_100k"] = df["beds_per_100k"].round(1)

    
    # 3. Add Vaccination Data
    
    df = df.merge(vax, left_on="FIPS", right_on="fips", how="left")
    df = df.drop(columns=["fips"])  # remove duplicate key

   
    # 4. Add COVID Monthly Data
   
    df = df.merge(covid, left_on="FIPS", right_on="fips", how="left")
    df = df.drop(columns=["fips"])  # remove duplicate key

   
    # 5. Scale COVID New Cases/Deaths Per 100k Pop
    
    pop_col = "Population"

   
    covid_cols = [c for c in df.columns if "cases_" in c or "deaths_" in c]

   
    df[pop_col] = pd.to_numeric(df[pop_col], errors="coerce")
    for col in covid_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # drop invalid rows
    df = df.dropna(subset=[pop_col] + covid_cols)

    # scale values per 100K
    for col in covid_cols:
        df[col] = (df[col] / df[pop_col]) * 100000
        df[col] = df[col].round(2)                                          
        numeric_cols = df.select_dtypes(include=["number"]).columns         #remove rows with negative values
        df = df[(df[numeric_cols] >= 0).all(axis=1)]


    
    # 6. Save final master dataset
   
# DROP COLUMNS M, N, T, U

    df = df.drop(df.columns[[11]], axis=1)
    df = df.drop(df.columns[[11]], axis=1)
    df = df.drop(df.columns[[17]], axis=1)
    df = df.drop(df.columns[[17]], axis=1)
    df = df.replace("", pd.NA)

    df = df.dropna(how="any")
   

    output_file = OUTPUT_FOLDER + "master_dataset_final_scaled.csv"
    df.to_csv(output_file, index=False)

    
    return output_file








    
