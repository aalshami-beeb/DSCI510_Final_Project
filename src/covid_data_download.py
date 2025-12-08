import pandas as pd
from config import NYT_COVID_URL, START_DATE, END_DATE, OUTPUT_FOLDER


def download_covid_raw():
   

    # read selected columns from NYT GitHub CSV
    df = pd.read_csv(
        NYT_COVID_URL,
        usecols=['date','county','state','fips','cases','deaths'],
        dtype={'fips': str},
        parse_dates=['date']
    )

    # filter rows by date range
    df = df[(df['date'] >= pd.Timestamp(START_DATE)) &
            (df['date'] <= pd.Timestamp(END_DATE))]

    # fix FIPS formatting
    df['fips'] = df['fips'].astype(str).str.zfill(5)

    # save raw filtered file
    output_file = OUTPUT_FOLDER + "covid_raw_data.csv"
    df.to_csv(output_file, index=False)

    
    return output_file
