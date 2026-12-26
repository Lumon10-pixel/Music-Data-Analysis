Exact Duplicate Investigation

Objective: Identify and quantify exact duplicate records in the music dataset.

Methodology:

Used df.duplicated() to count additional duplicate rows.

Used df.duplicated(keep=False) to identify all rows involved in duplicate groups.

Grouped records using all dataset columns to calculate the frequency of each exact duplicate.

Used value_counts() to analyze the distribution of duplicate groups.

Results:

Total exact duplicate groups: 3,700

Total rows involved: 7,526

Additional duplicate rows: 3,826

96.8% of the groups appear exactly twice.

Maximum occurrences of a single record: 7

Duplicate frequency distribution:

3,580 groups appeared twice.

117 groups appeared three times.

2 groups appeared four times.

1 group appeared seven times.

There are 465 groups with at least one missing value among Track, artist, and genre.

There are 37 groups with all three columns empty.

Key finding:

Approximately 96.8% of duplicate groups contain exactly two identical records. Although exact duplicates were identified, further consideration is required before removing them because identical listening records may represent repeated activity, and the dataset does not provide enough information to establish their origin.

Cleaning decision: We will not delete records or automatically fill in values. First, we must consider whether the rows represent legitimate playback events or duplicates introduced into the data.