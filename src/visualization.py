# visualization.py
# This script creates all figures used in the final project.

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import linregress
from config import OUTPUT_FOLDER


def run_visualizations():

    print("Running visualizations...")

    # load final dataset
    df = pd.read_csv(OUTPUT_FOLDER + "master_dataset_final_scaled.csv")

    # ---------------------------------------------------
    # helper function for simple regression scatter plots
    # ---------------------------------------------------
    def make_plot(x, y, xlabel, ylabel, title, filename):

        # linear regression
        slope, intercept, r_val, p_val, std_err = linregress(x, y)

        # prediction line
        line_x = np.linspace(x.min(), x.max(), 200)
        line_y = slope * line_x + intercept

        # SD band around the regression line
        residuals = y - (slope * x + intercept)
        sd_res = residuals.std()
        upper = line_y + sd_res
        lower = line_y - sd_res

        plt.figure(figsize=(10, 6))

        # scatter
        sns.scatterplot(x=x, y=y, alpha=0.5)

        # regression line
        plt.plot(line_x, line_y, color="red", linewidth=2)

        # shading for SD
        plt.fill_between(line_x, lower, upper, color="red", alpha=0.15)

        plt.xlabel(xlabel)
        plt.ylabel(ylabel)
        plt.title(title)

        # display r and slope
        plt.text(
            0.05, 0.95,
            f"r = {x.corr(y):.3f}\nslope = {slope:.4f}",
            transform=plt.gca().transAxes,
            fontsize=12,
            verticalalignment="top"
        )

        plt.grid(alpha=0.3)
        plt.tight_layout()

        # save figure only
        plt.savefig(OUTPUT_FOLDER + filename, dpi=150)
        plt.close()

    # ==========================================================
    # 1. Beds per 100k vs COVID outcomes
    # ==========================================================
    filtered = df[df["beds_per_100k"] <= 500]

    make_plot(filtered["beds_per_100k"], filtered["cases_2021_05"],
              "Hospital Beds per 100k", "Cases (May 2021)",
              "Beds per 100k vs Cases", "beds_vs_cases.png")

    make_plot(filtered["beds_per_100k"], filtered["vax_2021_05"],
              "Hospital Beds per 100k", "Vaccination (%)",
              "Beds per 100k vs Vaccination", "beds_vs_vax.png")

    make_plot(filtered["beds_per_100k"], filtered["deaths_2021_05"],
              "Hospital Beds per 100k", "Deaths (May 2021)",
              "Beds per 100k vs Deaths", "beds_vs_deaths.png")

    # ==========================================================
    # 2. Unemployment vs outcomes
    # ==========================================================
    for col, label in {
        "cases_2021_05": "COVID Cases",
        "deaths_2021_05": "COVID Deaths",
        "vax_2021_05": "Vaccination (%)"
    }.items():
        make_plot(df["Unemployment_%"], df[col],
                  "Unemployment (%)", label,
                  f"Unemployment vs {label}",
                  f"unemp_vs_{col}.png")

    # ==========================================================
    # 3. Poverty vs outcomes
    # ==========================================================
    for col, label in {
        "cases_2021_05": "COVID Cases",
        "deaths_2021_05": "COVID Deaths",
        "vax_2021_05": "Vaccination (%)"
    }.items():
        make_plot(df["Poverty_%"], df[col],
                  "Poverty (%)", label,
                  f"Poverty vs {label}",
                  f"poverty_vs_{col}.png")

    # ==========================================================
    # 4. High School Education vs outcomes
    # ==========================================================
    for col, label in {
        "cases_2021_05": "COVID Cases",
        "deaths_2021_05": "COVID Deaths",
        "vax_2021_05": "Vaccination (%)"
    }.items():
        make_plot(df["High_School_%"], df[col],
                  "High School Education (%)", label,
                  f"High School vs {label}",
                  f"hs_vs_{col}.png")

    # ==========================================================
    # 5. Bachelor's Degree vs outcomes
    # ==========================================================
    for col, label in {
        "cases_2021_05": "COVID Cases",
        "deaths_2021_05": "COVID Deaths",
        "vax_2021_05": "Vaccination (%)"
    }.items():
        make_plot(df["Bachelor_%"], df[col],
                  "Bachelor's Degree (%)", label,
                  f"Bachelor Degree vs {label}",
                  f"bach_vs_{col}.png")

    # ==========================================================
    # 6. Time series by education group
    # ==========================================================
    bins = [0, 20, 30, 40, 50, 100]
    labels = ["0–20%", "20–30%", "30–40%", "40–50%", "50%+"]
    df["Bachelor_Group"] = pd.cut(df["Bachelor_%"], bins=bins, labels=labels)

    case_cols  = ["cases_2020_12","cases_2021_01","cases_2021_02","cases_2021_03","cases_2021_04","cases_2021_05"]
    vax_cols   = ["vax_2020_12","vax_2021_01","vax_2021_02","vax_2021_03","vax_2021_04","vax_2021_05"]
    death_cols = ["deaths_2020_12","deaths_2021_01","deaths_2021_02","deaths_2021_03","deaths_2021_04","deaths_2021_05"]

    case_ts  = df.groupby("Bachelor_Group")[case_cols].mean()
    vax_ts   = df.groupby("Bachelor_Group")[vax_cols].mean()
    death_ts = df.groupby("Bachelor_Group")[death_cols].mean()

    months = ["Dec 2020","Jan 2021","Feb 2021","Mar 2021","Apr 2021","May 2021"]

    case_ts.columns  = months
    vax_ts.columns   = months
    death_ts.columns = months

    # --------- Time series plots with y-axis labels ---------

    time_series_settings = [
        ("COVID Cases vs Bachelor Education Over Time", case_ts, "cases_time_series.png", "Cases per 100k"),
        ("Vaccination vs Bachelor Education Over Time", vax_ts, "vax_time_series.png", "Vaccination (%)"),
        ("COVID Deaths vs Bachelor Education Over Time", death_ts, "deaths_time_series.png", "Deaths per 100k")
    ]

    for title, ts, fname, ylabel in time_series_settings:
        plt.figure(figsize=(12, 6))
        for group in labels:
            plt.plot(months, ts.loc[group], marker="o", linewidth=2, label=group)
        plt.title(title)
        plt.xlabel("Month")
        plt.ylabel(ylabel)     # <-- Added Y-axis label
        plt.xticks(rotation=45)
        plt.legend()
        plt.tight_layout()
        plt.savefig(OUTPUT_FOLDER + fname, dpi=150)
        plt.close()

    # ==========================================================
    # 7. Correlation Heatmap
    # ==========================================================
    cols = [
        "beds_per_100k",
        "vax_2021_05",
        "Median_Income",
        "High_School_%",
        "Bachelor_%",
        "Poverty_%",
        "Unemployment_%",
        "cases_2021_05",
        "deaths_2021_05"
    ]

    corr = df[cols].corr()

    plt.figure(figsize=(10, 8))
    sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", linewidths=0.5)
    plt.title("Correlation Heatmap")
    plt.tight_layout()
    plt.savefig(OUTPUT_FOLDER + "correlation_heatmap.png", dpi=150)
    plt.close()

    print("Visualizations complete.")
