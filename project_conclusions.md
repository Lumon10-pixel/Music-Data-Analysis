Project Conclusions

1. Key Findings

The exploratory data analysis revealed several patterns in the music activity dataset:

City Distribution

Springfield accounted for approximately 69.7% of all records, while Shelbyville represented 30.3%. This shows that most records in the dataset came from Springfield.

Activity by Day

Friday had the highest number of records (23,149), followed closely by Monday (22,697). Wednesday had the lowest activity, with 19,233 records.

Music Genres

Pop was the most frequently recorded genre, with 8,850 records, followed by dance and rock.

Listening Activity by Hour

The highest number of records was observed at 8 PM, with 11,470 records. The hours of 2 PM and 1 PM followed with 11,377 and 10,982 records, respectively.

Activity by City and Hour

The peak hours differed between the two cities. Springfield reached its highest recorded activity at 8 PM (7,961 records), while Shelbyville peaked at 2 PM (3,621 records).

Most Frequent Artists and Tracks

Kartvelli was the most frequently recorded artist, with 136 records. Brand was the most frequently recorded track, also with 136 records.

2. Data Limitations

Several limitations should be considered when interpreting the results of this analysis:

Missing Music Information

Some records contained missing values in the Track, artist, or genre columns. These records were retained because other information, such as user ID, city, time, and day, could still be useful for the analysis.

Duplicate Records

The dataset contained exact duplicate rows. These records were not automatically removed because there was insufficient evidence to determine whether they represented accidental duplicates or repeated activity.

Inconsistent Artist and Genre Information

Some tracks were associated with multiple artist or genre values. Without a reliable reference source, it was not possible to determine which values were correct. Therefore, the original information was preserved.

Unequal Record Distribution Between Cities

Springfield contributed significantly more records than Shelbyville. This difference in dataset size should be considered when comparing activity between the two cities.

Limited Time and Day Coverage

The dataset only included records from Monday, Wednesday, and Friday. Therefore, the results cannot represent listening activity across the entire week.

Additionally, some hours had considerably fewer records than others. The available information does not establish the reason for these differences.

Scope of the Analysis

The analysis focused on record frequency rather than unique listening sessions or individual users. Therefore, a higher number of records does not necessarily mean more unique listeners or confirmed music plays.

3. Final Conclusion

This project provided an opportunity to explore and analyze music activity data using Python, pandas, and Matplotlib.

The analysis identified patterns in record distribution across cities, days, and hours, as well as the most frequently recorded music genres, artists, and tracks.

The data cleaning process was an important part of the project. Missing values, duplicate records, and inconsistent information were carefully investigated before making decisions. Records were preserved whenever there was insufficient evidence to justify removing or modifying them.

Although the dataset has limitations, the exploratory analysis provided useful insights into the available information and demonstrated the importance of data quality when interpreting results.

Overall, this project strengthened practical skills in data cleaning, exploratory data analysis, data visualization, and documentation using Python.