# ============================================
# analysis.py
# Single function for full analysis pipeline
# ============================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from statsmodels.stats.multicomp import pairwise_tukeyhsd
from config import OUTPUT_FOLDER


def run_analysis():


    print("Analyzing")

    # --------------------------------------------------
    # Load dataset
    # --------------------------------------------------
    df = pd.read_csv(OUTPUT_FOLDER + "master_dataset_final_scaled.csv")

    # --------------------------------------------------
    # Create Bachelor % Groups
    # --------------------------------------------------
    bins = [0, 20, 30, 40, 50, 100]
    labels = ["0–20%", "20–30%", "30–40%", "40–50%", "50%+"]
    df["Bachelor_Group"] = pd.cut(df["Bachelor_%"], bins=bins, labels=labels, include_lowest=True)

  
    # Variables to analyze
   
    targets = {
        "cases_2021_05":  "COVID Cases per 100K (May 2021)",
        "vax_2021_05":    "Vaccination Rate (%) (May 2021)",
        "deaths_2021_05": "COVID Deaths per 100K (May 2021)"
    }

    # --------------------------------------------------
    # Internal helper: convert p-values to significance stars
    # --------------------------------------------------
    def p_to_star(p):
        if p < 0.001: return "***"
        if p < 0.01:  return "**"
        if p < 0.05:  return "*"
        return "ns"

    # --------------------------------------------------
    # LOOP THROUGH VARIABLES AND GENERATE:
    # - Barplots w/ significance stars
    # - Heatmaps of Tukey significance
    # --------------------------------------------------
    for var, title in targets.items():

        

        # Tukey test
        tukey = pairwise_tukeyhsd(
            endog=df[var],
            groups=df["Bachelor_Group"],
            alpha=0.05
        )

        tk = pd.DataFrame(tukey.summary().data[1:], columns=tukey.summary().data[0])

        # =======================================================
        # BARPLOT
        # =======================================================
        means = df.groupby("Bachelor_Group")[var].mean()
        stds = df.groupby("Bachelor_Group")[var].std()
        x = np.arange(len(labels))

        plt.figure(figsize=(10, 6))
        plt.bar(x, means.values, yerr=stds.values, color="steelblue", capsize=6, alpha=0.85)
        plt.xticks(x, labels)
        plt.ylabel(title)
        plt.xlabel("Bachelor % Group")
        plt.title(f"{title} by Education Level")

        # Add significance stars
        ymax = (means + stds).max() * 1.10
        h = ymax * 0.05

        for _, row in tk.iterrows():
            g1, g2, p = row["group1"], row["group2"], row["p-adj"]
            star = p_to_star(p)

            if star != "ns":
                i, j = labels.index(g1), labels.index(g2)
                x1, x2 = min(i, j), max(i, j)
                y = ymax
                plt.plot([x1, x1, x2, x2], [y, y+h, y+h, y], color="black")
                plt.text((x1+x2)/2, y+h, star, ha="center", fontsize=14)
                ymax += h * 1.4

        plt.tight_layout()
        barplot_path = OUTPUT_FOLDER + f"barplot_{var}.png"
        plt.savefig(barplot_path, dpi=300, bbox_inches="tight")
        plt.close()

        

        # =======================================================
        # HEATMAP
        # =======================================================
        mat = pd.DataFrame(0, index=labels, columns=labels, dtype=float)

        for _, row in tk.iterrows():
            g1, g2, p = row["group1"], row["group2"], row["p-adj"]
            mat.loc[g1, g2] = 1 if p < 0.05 else 0
            mat.loc[g2, g1] = 1 if p < 0.05 else 0

        plt.figure(figsize=(8, 6))
        sns.heatmap(mat, annot=True, cmap="coolwarm", fmt=".0f",
                    linewidths=1, linecolor="black",
                    cbar_kws={"label": "Significant Difference (1 = Yes, 0 = No)"})
        plt.title(f"Significance Heatmap — {title}")
        plt.tight_layout()

        heatmap_path = OUTPUT_FOLDER + f"heatmap_{var}.png"
        plt.savefig(heatmap_path, dpi=300, bbox_inches="tight")
        plt.close()

        

    print("\n Analysis Complete")



if __name__ == "__main__":
    run_analysis()
