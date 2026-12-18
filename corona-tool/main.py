import sys

from analysis import analyze_state_age, show_deaths_chart, show_top_days
from data_loader import get_age_group_ids, get_states, load_cases, load_deaths


def menu(case_rows, death_rows):
    while True:
        print("")
        print("--- Corona Analysis ---")
        print("1) Analyze state + age group (new cases)")
        print("2) Analyze state + age group (7-day incidence)")
        print("3) Top days for state + age group")
        print("4) Daily deaths in Germany")
        print("5) Show all federal states")
        print("6) Show all age group IDs")
        print("q) Quit")
        choice = input("> ").strip()

        if choice == "1":
            state = input("Federal state: ").strip()
            age_id = input("Age group ID: ").strip()
            analyze_state_age(case_rows, state, age_id, metric="cases")
        elif choice == "2":
            state = input("Federal state: ").strip()
            age_id = input("Age group ID: ").strip()
            analyze_state_age(case_rows, state, age_id, metric="incidence")
        elif choice == "3":
            state = input("Federal state: ").strip()
            age_id = input("Age group ID: ").strip()
            show_top_days(case_rows, state, age_id)
        elif choice == "4":
            show_deaths_chart(death_rows)
        elif choice == "5":
            print(get_states(case_rows))
        elif choice == "6":
            print(get_age_group_ids(case_rows))
        elif choice == "q":
            sys.exit(0)
        else:
            print("Unknown option.")


def main():
    case_rows = load_cases()
    death_rows = load_deaths()
    print(f"Loaded {len(case_rows)} case rows and {len(death_rows)} death rows.")
    menu(case_rows, death_rows)


if __name__ == "__main__":
    main()
