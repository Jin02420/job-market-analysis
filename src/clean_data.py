import pandas as pd
import re

print("="*60)
print("DATA CLEANING & PREPARATION")
print("="*60)

df = pd.read_csv('data/raw_jobs.csv')

print(f"\nLoaded {len(df)} jobs")

print("\nCleaning job titles...")
df['Title_Clean'] = df['Title'].str.strip()
df['Title_Clean'] = df['Title_Clean'].str.replace(r'\s+', ' ', regex=True)

title_mapping = {
    'data analyst': 'Data Analyst',
    'business analyst': 'Business Analyst',
    'data scientist': 'Data Scientist',
    'bi analyst': 'BI Analyst',
    'analytics engineer': 'Analytics Engineer',
    'senior data analyst': 'Senior Data Analyst',
    'junior data analyst': 'Junior Data Analyst'
}

for key, value in title_mapping.items():
    df.loc[df['Title_Clean'].str.lower().str.contains(key, na=False), 'Title_Category'] = value

df['Title_Category'] = df['Title_Category'].fillna('Other Analyst')

print("\nStandardizing locations...")
df['Location_Clean'] = df['Location'].str.strip()
df['Location_Clean'] = df['Location_Clean'].fillna('Remote')

df['City'] = df['Location_Clean'].str.split(',').str[0]
df['City'] = df['City'].str.strip()

print("\nExtracting seniority levels...")
df['Seniority'] = 'Mid-Level'
df.loc[df['Title'].str.contains('Senior|Lead|Principal', case=False, na=False), 'Seniority'] = 'Senior'
df.loc[df['Title'].str.contains('Junior|Entry|Associate', case=False, na=False), 'Seniority'] = 'Junior'

print("\nCalculating average salaries...")
df['Salary_Avg'] = (df['Salary_Min'] + df['Salary_Max']) / 2
df['Salary_Avg'] = df['Salary_Avg'].fillna(75000)

print("\nExtracting top skills...")
all_skills = []
for tags in df['Tags'].dropna():
    skills = [s.strip() for s in str(tags).split(',')]
    all_skills.extend(skills)

skills_count = pd.Series(all_skills).value_counts()
top_skills = skills_count.head(20)

print("\nTop 15 In-Demand Skills:")
for skill, count in top_skills.head(15).items():
    print(f"  {skill}: {count}")

skills_df = pd.DataFrame({
    'Skill': top_skills.index,
    'Job_Count': top_skills.values,
    'Percentage': (top_skills.values / len(df) * 100).round(1)
})
skills_df.to_csv('data/top_skills.csv', index=False)
print(f"\nSaved top skills to: data/top_skills.csv")

print("\nCreating salary analysis...")
salary_by_title = df.groupby('Title_Category').agg({
    'Salary_Avg': 'mean',
    'Company': 'count'
}).round(0)
salary_by_title.columns = ['Avg_Salary', 'Job_Count']
salary_by_title = salary_by_title.sort_values('Avg_Salary', ascending=False)
salary_by_title.to_csv('data/salary_by_title.csv')
print(f"Saved salary analysis to: data/salary_by_title.csv")

print("\nLocation analysis...")
location_summary = df.groupby('City').agg({
    'Company': 'count',
    'Salary_Avg': 'mean'
}).round(0)
location_summary.columns = ['Job_Count', 'Avg_Salary']
location_summary = location_summary.sort_values('Job_Count', ascending=False)
location_summary.to_csv('data/jobs_by_location.csv')
print(f"Saved location data to: data/jobs_by_location.csv")

print("\nSaving cleaned dataset...")
df.to_csv('data/clean_jobs.csv', index=False)
print(f"Saved cleaned data to: data/clean_jobs.csv")

print("\n" + "="*60)
print("CLEANING SUMMARY")
print("="*60)
print(f"\nTotal jobs: {len(df)}")
print(f"Jobs with salary data: {df['Salary_Avg'].notna().sum()}")
print(f"Unique job titles: {df['Title_Category'].nunique()}")
print(f"Unique cities: {df['City'].nunique()}")
print(f"Unique companies: {df['Company'].nunique()}")

print("\nJob distribution by seniority:")
print(df['Seniority'].value_counts())

print("\nJob distribution by category:")
print(df['Title_Category'].value_counts())

print("\n" + "="*60)
print("✓ DATA CLEANING COMPLETE")
print("="*60)
print("\nFiles created:")
print("  1. data/clean_jobs.csv - Main cleaned dataset")
print("  2. data/top_skills.csv - Top skills analysis")
print("  3. data/salary_by_title.csv - Salary by job title")
print("  4. data/jobs_by_location.csv - Jobs by location")
print("\nReady for Tableau visualization!")