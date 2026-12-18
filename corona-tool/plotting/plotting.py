import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats

# Legacy plotting helpers from the earlier prototype.
# Age group ID decoding from the RKI database export:
#   1 -> 00-04
#   2 -> 05-14
#   3 -> 15-34
#   4 -> 35-59
#   5 -> 60-79
#   6 -> 80+

AGE_GROUP_LABELS = {
    "1": "00-04",
    "2": "05-14",
    "3": "15-34",
    "4": "35-59",
    "5": "60-79",
    "6": "80+",
}


def plot_age_distribution(rows, state):
    sns.set_theme(style="whitegrid")
    totals = {}
    for row in rows:
        if row["Bundesland"] != state:
            continue
        gid = row["Altersgruppe_id"]
        label = AGE_GROUP_LABELS.get(gid, gid)
        totals[label] = totals.get(label, 0) + int(row["Faelle_neu"])

    labels = list(totals.keys())
    values = list(totals.values())
    plt.figure(figsize=(10, 5))
    sns.barplot(x=labels, y=values)
    plt.title(f"Cases by age group - {state}")
    plt.ylabel("Cases")
    plt.tight_layout()
    plt.show()


def plot_linear_trend(x_numeric, y_numeric, title="Trend"):
    slope, intercept, r_value, _, _ = stats.linregress(x_numeric, y_numeric)
    fitted = [slope * x + intercept for x in x_numeric]
    plt.figure(figsize=(12, 6))
    plt.scatter(x_numeric, y_numeric, alpha=0.4, label="Observed")
    plt.plot(x_numeric, fitted, color="red", label=f"Fit (r={r_value:.2f})")
    plt.title(title)
    plt.legend()
    plt.tight_layout()
    plt.show()
