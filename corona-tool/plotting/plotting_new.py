import matplotlib.pyplot as plt


def parse_column(rows, col_name):
    vals = []
    for r in rows:
        vals.append(r[col_name])
    if all(v.isdigit() for v in vals):
        res = []
        for v in vals:
            res.append(int(v))
        return res
    return vals


def build_ticks(dates, step=60, positions=[], labels=[]):
    for i in range(len(dates)):
        if i % step == 0:
            positions.append(i)
            labels.append(dates[i])
    return positions, labels


def plot_state_series(rows, state, age_id, metric="cases"):
    x = []
    for r in rows:
        x.append(r["Meldedatum"])

    if metric == "cases" or "new_cases":
        col = "Faelle_neu"
        color = "tab:blue"
        ylabel = "New Cases"
    elif metric == "incidence":
        col = "Inzidenz_7-Tage"
        color = "tab:orange"
        ylabel = "7-Day Incidence"
    else:
        col = "Faelle_gesamt"
        color = "tab:green"
        ylabel = "Total Cases"

    y = parse_column(rows, col)

    plt.figure(figsize=(14, 7))
    plt.plot(x, y, color=color)
    plt.title(state + " - Group " + str(age_id) + " (" + metric + ")")
    plt.xlabel("Date")
    plt.ylabel(ylabel)
    pos, lbl = build_ticks(x)
    plt.xticks(pos, lbl, rotation=90)
    plt.tight_layout()
    plt.show()


def plot_deaths(death_rows):
    x = []
    for r in death_rows:
        x.append(r["Berichtsdatum"])

    y = parse_column(death_rows, "Todesfaelle_neu")

    plt.figure(figsize=(14, 7))
    plt.plot(x, y, color="red")
    plt.title("Daily Cases in Germany")
    plt.xlabel("Date")
    plt.ylabel("New Cases")
    pos, lbl = build_ticks(x)
    plt.xticks(pos, lbl, rotation=90)
    plt.tight_layout()
    plt.show()
