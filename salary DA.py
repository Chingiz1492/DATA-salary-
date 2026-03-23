import pandas as pd
from jobspy import scrape_jobs

def collect_data():
    print("--- Initiating Data Collection ---")
    try:
        # Searching positions.
        jobs = scrape_jobs(
            site_name=["indeed", "linkedin", "zip_recruiter"],
            search_term="Data Scientist, Data Engineer, Data Analyst, Data Architect",
            location="USA",
            results_wanted=50,
            country_indeed='USA'
        )

        if not jobs.empty:
            # saving result
            jobs.to_csv('data_practitioner_raw.csv', index=False, encoding='utf-8')
            print(f"Success! File 'data_practitioner_raw.csv' created. Found: {len(jobs)}")
        else:
            print("No vacancies found. Try a different query.")

    except Exception as e:
        print(f"Script execution error: {e}")

if __name__ == "__main__":
    collect_data()