import pandas as pd
import random
from datetime import datetime, timedelta

print("="*60)
print("GENERATING SAMPLE JOB MARKET DATA")
print("="*60)

NUM_JOBS = 250

job_titles = [
    "Data Analyst", "Junior Data Analyst", "Senior Data Analyst",
    "Business Analyst", "Data Scientist", "BI Analyst",
    "Analytics Specialist", "Data Engineer", "Business Intelligence Analyst",
    "Marketing Analyst", "Financial Analyst", "Operations Analyst"
]

companies = [
    "RBC", "TD Bank", "Scotiabank", "BMO", "CIBC",
    "Shopify", "Amazon Canada", "Microsoft Canada", "Google Canada",
    "Telus", "Bell Canada", "Rogers Communications",
    "Deloitte", "PwC", "EY", "KPMG", "Accenture",
    "Walmart Canada", "Loblaws", "Canadian Tire",
    "Intact Insurance", "Manulife", "Sun Life Financial",
    "Air Canada", "WestJet", "Bombardier",
    "CGI", "IBM Canada", "SAP Canada"
]

cities = [
    "Toronto, ON", "Vancouver, BC", "Montreal, QC", 
    "Calgary, AB", "Ottawa, ON", "Edmonton, AB",
    "Mississauga, ON", "Winnipeg, MB", "Quebec City, QC",
    "Hamilton, ON", "Kitchener, ON", "London, ON",
    "Victoria, BC", "Halifax, NS", "Markham, ON"
]

skills_pool = [
    "SQL", "Python", "Excel", "Tableau", "Power BI",
    "R", "SAS", "SPSS", "ETL", "Data Warehousing",
    "Machine Learning", "Statistics", "A/B Testing",
    "Google Analytics", "Looker", "Snowflake", "AWS",
    "Azure", "Pandas", "NumPy", "Matplotlib", "Seaborn"
]

contract_types = ["Full-time", "Contract", "Part-time", "Temporary"]

jobs = []

for i in range(NUM_JOBS):
    title = random.choice(job_titles)
    
    if "Junior" in title or "Analyst" == title.split()[-1]:
        salary_min = random.randint(50000, 70000)
        salary_max = salary_min + random.randint(10000, 20000)
    elif "Senior" in title or "Lead" in title:
        salary_min = random.randint(85000, 120000)
        salary_max = salary_min + random.randint(15000, 30000)
    else:
        salary_min = random.randint(65000, 90000)
        salary_max = salary_min + random.randint(10000, 25000)
    
    num_skills = random.randint(5, 12)
    required_skills = random.sample(skills_pool, num_skills)
    
    description = f"We are seeking a {title} to join our team. "
    description += f"Required skills: {', '.join(required_skills[:5])}. "
    description += f"Experience with {', '.join(required_skills[5:8])} is a plus. "
    description += "Strong analytical and communication skills required."
    
    days_ago = random.randint(1, 30)
    posted_date = datetime.now() - timedelta(days=days_ago)
    
    job = {
        'Title': title,
        'Company': random.choice(companies),
        'Location': random.choice(cities),
        'Salary_Min': salary_min,
        'Salary_Max': salary_max,
        'Salary': f"${salary_min:,} - ${salary_max:,}",
        'Description': description,
        'Required_Skills': ', '.join(required_skills),
        'Contract_Type': random.choice(contract_types),
        'Posted_Date': posted_date.strftime('%Y-%m-%d'),
        'Date_Scraped': datetime.now().strftime('%Y-%m-%d'),
        'Source': 'Sample Data'
    }
    
    jobs.append(job)

df = pd.DataFrame(jobs)

output_file = 'data/raw_jobs.csv'
df.to_csv(output_file, index=False)

print(f"\nGenerated {len(df)} job postings")
print(f"Saved to: {output_file}")

print("\n" + "="*60)
print("DATA SUMMARY")
print("="*60)
print(f"\nTotal jobs: {len(df)}")
print(f"Companies: {df['Company'].nunique()}")
print(f"Locations: {df['Location'].nunique()}")
print(f"Salary range: ${df['Salary_Min'].min():,} - ${df['Salary_Max'].max():,}")
print(f"Average salary: ${df['Salary_Min'].mean():,.0f} - ${df['Salary_Max'].mean():,.0f}")

print("\nTop 5 Job Titles:")
print(df['Title'].value_counts().head())

print("\nTop 5 Locations:")
print(df['Location'].value_counts().head())

print("\nTop 5 Skills:")
all_skills = []
for skills in df['Required_Skills']:
    all_skills.extend([s.strip() for s in skills.split(',')])
skills_df = pd.Series(all_skills)
print(skills_df.value_counts().head())

print("\nSample jobs:")
print(df[['Title', 'Company', 'Location', 'Salary']].head(3))

print("\n" + "="*60)
print("SAMPLE DATA GENERATION COMPLETE")
print("="*60)