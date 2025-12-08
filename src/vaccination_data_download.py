import pandas as pd
from config import CDC_VACCINATION_URL, START_DATE, END_DATE, OUTPUT_FOLDER


def download_vaccination_raw():


    # read the dataset in chunks because it is very large
    chunks = pd.read_csv(
        CDC_VACCINATION_URL,
        usecols=['date', 'fips', 'recip_county', 'recip_state', 'series_complete_pop_pct'],
        dtype={'fips': str},
        parse_dates=['date'],
        chunksize=500_000,
        low_memory=False
    )

    filtered_chunks = []

    # filter each chunk by date
    for chunk in chunks:
        mask = (chunk['date'] >= pd.Timestamp(START_DATE)) & \
               (chunk['date'] <= pd.Timestamp(END_DATE))
        filtered_chunks.append(chunk.loc[mask])

    # combine all filtered parts
    vax = pd.concat(filtered_chunks, ignore_index=True)

    # raw output file
    output_file = OUTPUT_FOLDER + "vaccination_raw_data.csv"

    # save raw data
    vax.to_csv(output_file, index=False)

   
    return output_file
