from utils.job_search import search_jobs

locations = [
    "United States",
    "United Kingdom",
    "Germany",
    "Netherlands",
    "Australia",
    "India"
]

for location in locations:
    print(f"\n========== {location} ==========\n")

    jobs = search_jobs(
        keywords="Python AI Remote",
        location=location
    )

    print(jobs)