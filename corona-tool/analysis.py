from data_loader import filter_rows
from plotting.plotting_new import plot_deaths, plot_state_series


def analyze_state_age(case_rows, state, age_group_id, metric="cases", show_plot=True):
    rows = filter_rows(case_rows, state, age_group_id)
    if len(rows) == 0:
        print("No data found for", state, age_group_id)
        return

    total_cases = 0
    max_cases = 0
    max_cases_date = ""
    max_incidence = 0.0
    max_incidence_date = ""
    population = 0

    for r in rows:
        daily = int(r["Faelle_neu"])
        inc = float(r["Inzidenz_7-Tage"])
        total_cases += daily
        if daily > max_cases:
            max_cases = daily
            max_cases_date = r["Meldedatum"]
        if inc > max_incidence:
            max_incidence = inc
            max_incidence_date = r["Meldedatum"]
        population = int(r["Bevoelkerung"])

    days = len(rows)
    print("")
    print(f"=== {state} / Age Group ID {age_group_id} ===")
    print("Population:", population)
    print("Days in dataset:", days)
    print("Total reported cases:", total_cases)
    print("Average per day:", round(total_cases / days, 2))
    print("Highest single day:", max_cases, "on", max_cases_date)
    print("Highest 7-day incidence:", max_incidence, "on", max_incidence_date)

    if show_plot:
        plot_state_series(rows, state, age_group_id, metric=metric)


def show_top_days(case_rows, state, age_group_id, n=10):
    rows = filter_rows(case_rows, state, age_group_id)
    if len(rows) == 0:
        print("No data found for", state, age_group_id)
        return

    entries = []
    for r in rows:
        entries.append((int(r["Faelle_neu"]), r["Meldedatum"]))
    entries.sort(reverse=True)

    print("")
    print(f"Top {n} days in {state} (Age Group ID {age_group_id}):")
    for idx, (cases, date) in enumerate(entries[:n], start=1):
        print(f"{idx}. {date} - {cases} cases")


def show_deaths_chart(death_rows):
    plot_deaths(death_rows)


# def compare_states(case_rows, state1, state2):
#     # TODO: compare two federal states
#     pass
