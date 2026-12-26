Music Data Analysis

Project Overview

This project explores a music activity dataset to identify patterns in record distribution across cities, days, and hours, as well as the most frequently recorded music genres, artists, and tracks.

The project was developed using Python, pandas, and Matplotlib, following a structured process of data understanding, data cleaning, exploratory data analysis, and visualization.

Project Objectives

Understand the structure and quality of the original dataset.

Identify and investigate missing values and duplicate records.

Examine patterns in music activity across cities, days, and hours.

Identify the most frequently recorded genres, artists, and tracks.

Present findings through data visualizations.

Tools and Technologies

Python: Main programming language.

Pandas: Data manipulation and analysis.

Matplotlib: Data visualization.

Visual Studio Code: Development environment.

Project Workflow

1. Data Understanding

Initial exploration of the original dataset, including its structure, columns, and data types.

2. Data Investigation and Cleaning

Investigation of missing values, duplicate records, and inconsistencies in artist and genre information.

Cleaning decisions were based on the available evidence. Records were preserved when there was insufficient justification for removing or modifying them.

3. Exploratory Data Analysis (EDA)

Analysis of:

Records by city.

Records by day.

Top 10 music genres.

Listening activity by hour.

Listening activity by city and hour.

Listening activity by day and hour.

Top 10 artists.

Top 10 most frequent tracks.

4. Data Visualization

Creation of charts using Matplotlib to communicate the main findings.

Key Findings

Springfield accounted for approximately 69.7% of all records.

Friday had the highest number of records.

Pop was the most frequently recorded music genre.

8 PM was the hour with the highest number of records.

Springfield's peak activity occurred at 8 PM, while Shelbyville's occurred at 2 PM.

Kartvelli was the most frequently recorded artist.

Brand was the most frequently recorded track.

## Project Structure

```text
Music_Data_Analysis/
│
├── data/
│   ├── music_project_en.csv
│   └── music_project_clean.csv
│
├── documentation/
│   ├── duplicate_investigation.md
│   ├── exploratory_data_analysis.md
│   ├── missing_music_information.md
│   ├── missing_artists_findings.md
│   └── project_conclusions.md
│
├── notebooks/
│   ├── 01_data_understanding.py
│   ├── 02_investigate_missing_artists.py
│   ├── 03_data_cleaning.py
│   └── 04_exploratory_data_analysis.py
│
├── reports/
│
├── visualizations/
│   ├── listening_activity_by_city.png
│   ├── records_by_city.png
│   ├── records_by_day.png
│   ├── top_10_artists.png
│   ├── top_10_tracks.png
│   └── top_music_genres.png
│
└── README.md
```

Data Limitations

The analysis is based on the records available in the dataset. Missing values, duplicate records, inconsistent information, and unequal record distribution between cities may affect the interpretation of results.

The analysis focuses on record frequency rather than unique listening sessions or individual users.

Conclusion

This project provided practical experience in data cleaning, exploratory data analysis, and data visualization using Python.

It also highlighted the importance of investigating data quality and making evidence-based decisions before interpreting analytical results.

Data Availability

The original dataset was provided as part of an educational project. Due to the platform's terms and conditions, the dataset files are not included in this public repository.

The analysis scripts, documentation, and visualizations are provided to demonstrate the data analysis process and findings.




