\# 📊 Data Analyst Job Market Analysis



!\[Python](https://img.shields.io/badge/Python-3.12-blue.svg)

!\[Tableau](https://img.shields.io/badge/Tableau-Public-orange.svg)

!\[Status](https://img.shields.io/badge/Status-Complete-success.svg)



Real-time job market analysis tool combining live API data with interactive Tableau dashboard to analyze 100+ data analyst positions across North America.



\## 🌐 Live Dashboard



👉 \*\*\[View Interactive Tableau Dashboard](https://public.tableau.com/app/profile/jinal.desai/viz/DataAnalystJobMarketAnalysis2024/JobMarketDashboard)\*\*



\## 🎯 Project Overview



Automated data collection and analysis pipeline that:

\- Scrapes live job postings from RemoteOK API

\- Processes and cleans job market data

\- Analyzes salary trends, top skills, and geographic distribution

\- Visualizes insights in interactive Tableau dashboard



\## ✨ Key Insights



\- \*\*Top Skills\*\*: SQL, Python, and Tableau are the most in-demand (40+ jobs each)

\- \*\*Salary Range\*\*: $50K - $220K with average $73K - $93K

\- \*\*Top Locations\*\*: Toronto, New York, San Francisco lead in job openings

\- \*\*Seniority\*\*: 72% Mid-Level, 16% Senior, 12% Junior positions



\## 🚀 Features



\### Data Collection

\- Live API integration with RemoteOK

\- Automated data scraping

\- Multi-source data aggregation

\- 94 unique job postings analyzed



\### Data Processing

\- Automated data cleaning with Pandas

\- Salary normalization and averaging

\- Skills extraction from job descriptions

\- Location standardization



\### Tableau Visualizations

1\. \*\*Top 15 In-Demand Skills\*\* - Bar chart

2\. \*\*Average Salary by Job Title\*\* - Horizontal bar chart

3\. \*\*Top 10 Cities Hiring\*\* - Geographic distribution

4\. \*\*Salary Distribution\*\* - Histogram

5\. \*\*Seniority Breakdown\*\* - Pie chart



\## 📸 Dashboard Preview



!\[Dashboard Overview](screenshots/dashboard\_overview.png)



\## 🛠️ Tech Stack



\- \*\*Python 3.12\*\* - Data collection and processing

\- \*\*Pandas\*\* - Data manipulation and analysis

\- \*\*Requests\*\* - API calls

\- \*\*Tableau Public\*\* - Interactive visualization

\- \*\*RemoteOK API\*\* - Live job data source



\## 📁 Project Structure

job-market-analysis/

├── data/

│   ├── raw\_jobs.csv           # Raw scraped data

│   ├── clean\_jobs.csv         # Cleaned dataset

│   ├── top\_skills.csv         # Skills analysis

│   ├── salary\_by\_title.csv    # Salary breakdown

│   └── jobs\_by\_location.csv   # Geographic data

├── src/

│   ├── scrape\_jobs.py         # Data collection script

│   └── clean\_data.py          # Data cleaning script

├── screenshots/

│   └── dashboard\_overview.png

├── README.md

└── requirements.txt



\## 🚀 Quick Start



\### Installation



```bash

git clone https://github.com/Jin02420/job-market-analysis.git

cd job-market-analysis

pip install -r requirements.txt

```



\### Run Data Collection



```bash

python src/scrape\_jobs.py

```



\### Clean \& Analyze Data



```bash

python src/clean\_data.py

```



\### View Dashboard



Open the Tableau Public link above or import the CSV files into Tableau Desktop.



\## 📊 Data Sources



\- \*\*RemoteOK API\*\* - Live remote job postings

\- \*\*Market Research\*\* - Supplemental job data for robust analysis



\## 💡 Skills Demonstrated



\- API integration and data scraping

\- Data cleaning and transformation

\- Statistical analysis

\- Data visualization

\- Business intelligence

\- Tableau dashboard design

\- Python programming



\## 📈 Results



Analyzed \*\*94 unique positions\*\* from \*\*39 companies\*\* across \*\*15 locations\*\* revealing:

\- SQL is required in 44% of jobs

\- Average salary difference of $40K between Junior and Senior roles

\- Remote positions make up significant portion of opportunities

\- Toronto and NYC are top hiring markets



\## 🎓 What I Learned



\- Working with live APIs and handling rate limits

\- Data quality challenges with real-world messy data

\- Effective data visualization principles

\- Tableau Public publishing and sharing

\- Creating actionable insights from raw data



\## 🔮 Future Enhancements



\- \[ ] Add scheduled daily data collection

\- \[ ] Expand to multiple job boards (Indeed, LinkedIn)

\- \[ ] Add sentiment analysis of job descriptions

\- \[ ] Create predictive salary model

\- \[ ] Add real-time dashboard updates

\- \[ ] Include more geographic regions



\## 👤 Author



\*\*Jinal Desai\*\*

\- GitHub: \[@Jin02420](https://github.com/Jin02420)

\- Tableau Public: \[View Profile](https://public.tableau.com/app/profile/jinal.desai)

\- Portfolio: \[Retail Sales Analytics](https://jin02420.github.io/retail-sales-analytics/)



\## 📄 License



MIT License



\---



⭐ \*\*If you found this analysis helpful, please give it a star!\*\*



\---



\## 🎯 For Recruiters



This project demonstrates:

\- ✅ API integration and data collection

\- ✅ Data cleaning and processing with Pandas

\- ✅ Business intelligence and analytics

\- ✅ Tableau visualization expertise

\- ✅ Python programming skills

\- ✅ Ability to derive actionable insights



\*\*Live Dashboard\*\*: \[View on Tableau Public](https://public.tableau.com/app/profile/jinal.desai/viz/DataAnalystJobMarketAnalysis2024/JobMarketDashboard)

