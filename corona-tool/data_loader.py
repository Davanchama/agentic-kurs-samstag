import csv
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent / "data"
CASES_FILE = DATA_DIR / "COVID-19-Faelle_7-Tage-Inzidenz_Bundeslaender_export.csv"
DEATHS_FILE = DATA_DIR / "COVID-19-Todesfaelle_Deutschland.csv"


def load_cases():
    rows = []
    with open(CASES_FILE, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append(row)
    return rows


def load_deaths():
    rows = []
    with open(DEATHS_FILE, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append(row)
    return rows


def get_states(case_rows):
    states = []
    for row in case_rows:
        state = row["Bundesland"]
        if state not in states:
            states.append(state)
    return states


def get_age_group_ids(case_rows):
    ids = []
    for row in case_rows:
        age_id = row["Altersgruppe_id"]
        if age_id not in ids:
            ids.append(age_id)
    return ids


def filter_rows(case_rows, state, age_group_id):
    result = []
    for row in case_rows:
        if row["Bundesland"] == state and row["Altersgruppe_id"] == age_group_id:
            result.append(row)
    return result
