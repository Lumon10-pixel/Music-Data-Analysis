# ==========================================
# PROJECT: MUSIC DATA ANALYSIS
# STAGE 3: DATA CLEANING
# ==========================================

import pandas as pd

# ------------------------------------------
# 1. LOAD DATASET
# ------------------------------------------

df = pd.read_csv("data/music_project_en.csv")

# Clean column names
df.columns = df.columns.str.strip()

# Create a working copy of the original dataset
df_clean = df.copy()

print("\nOriginal dataset shape:")
print(df.shape)

print("\nWorking dataset shape:")
print(df_clean.shape)

# ------------------------------------------
# 2. INVESTIGATE DUPLICATES
# ------------------------------------------

print("DATA CLEANING - DUPLICATE INVESTIGATION")

# Count exact duplicate records
print("\nEXACT DUPLICATE RECORDS:")
print(df.duplicated().sum())

# Display all records that are part of an exact duplicate group
exact_duplicates = df[
    df.duplicated(keep=False)
]

print("\nSAMPLE OF EXACT DUPLICATES:")
print(exact_duplicates.head(20))

# Count how many rows are marked as duplicates,
# including the first occurrence
print("\nTOTAL ROWS INVOLVED IN DUPLICATES:")
print(len(exact_duplicates))


# ------------------------------------------
# 3. INVESTIGATE POSSIBLE DUPLICATES
# ------------------------------------------

# Check repeated combinations of userID and Track
repeated_user_tracks = df[
    df.duplicated(
        subset=["userID", "Track"],
        keep=False
    )
]

print("\nREPEATED USER AND TRACK COMBINATIONS:")
print(len(repeated_user_tracks))

print("\nSAMPLE OF REPEATED USER AND TRACK:")
print(
    repeated_user_tracks[
        ["userID", "Track", "artist", "genre", "City", "time", "Day"]
    ].head(20)
)
# ------------------------------------------
# 4. INVESTIGATE REPEATED USER-TRACK RECORDS
# ------------------------------------------

# Group records by userID and Track
user_track_groups = (
    df.groupby(["userID", "Track"], dropna=False)
    .agg(
        total_records=("Track", "size"),
        unique_times=("time", "nunique"),
        unique_days=("Day", "nunique"),
        unique_artists=("artist", "nunique")
    )
    .reset_index()
)

# Keep combinations appearing more than once
repeated_user_track_groups = user_track_groups[
    user_track_groups["total_records"] > 1
]

print("\nREPEATED USER-TRACK GROUP ANALYSIS")

print("\nTotal repeated combinations:")
print(len(repeated_user_track_groups))

print("\nGroups with only one unique time:")
print(
    (repeated_user_track_groups["unique_times"] == 1).sum()
)

print("\nGroups with multiple unique times:")
print(
    (repeated_user_track_groups["unique_times"] > 1).sum()
)

print("\nSAMPLE OF REPEATED GROUPS:")
print(repeated_user_track_groups.head(20))
# ------------------------------------------
# 5. REVIEW GROUPS WITH MULTIPLE TIMES
# ------------------------------------------

multiple_time_groups = repeated_user_track_groups[
    repeated_user_track_groups["unique_times"] > 1
]

# Select user-track combinations for investigation
sample_groups = multiple_time_groups.head(10)

print("\nSAMPLE OF GROUPS WITH MULTIPLE TIMES")
print(sample_groups)

# Display original records for those groups
sample_records = df.merge(
    sample_groups[["userID", "Track"]],
    on=["userID", "Track"],
    how="inner"
)

print("\nORIGINAL RECORDS FOR SELECTED GROUPS")
print(
    sample_records.sort_values(
        ["userID", "Track", "Day", "time"]
    ).to_string(index=False)
)
# ------------------------------------------
# 6. INVESTIGATE ARTIST AND GENRE INCONSISTENCIES
# ------------------------------------------

user_track_details = (
    df.groupby(["userID", "Track"], dropna=False)
    .agg(
        total_records=("Track", "size"),
        unique_artists=("artist", "nunique"),
        unique_genres=("genre", "nunique")
    )
    .reset_index()
)

repeated_groups = user_track_details[
    user_track_details["total_records"] > 1
]

print("\nARTIST AND GENRE INCONSISTENCIES")

print("\nGroups with multiple artists:")
print(
    (repeated_groups["unique_artists"] > 1).sum()
)

print("\nGroups with multiple genres:")
print(
    (repeated_groups["unique_genres"] > 1).sum()
)
# ------------------------------------------
# 7. REVIEW ARTIST AND GENRE INCONSISTENCIES
# ------------------------------------------

inconsistent_groups = repeated_groups[
    (repeated_groups["unique_artists"] > 1) |
    (repeated_groups["unique_genres"] > 1)
]

print("\nTOTAL INCONSISTENT GROUPS:")
print(len(inconsistent_groups))

print("\nSAMPLE OF INCONSISTENT GROUPS:")
print(inconsistent_groups.head(15))

# Retrieve original records
inconsistent_records = df.merge(
    inconsistent_groups[["userID", "Track"]],
    on=["userID", "Track"],
    how="inner"
)

print("\nORIGINAL RECORDS OF INCONSISTENT GROUPS:")
print(
    inconsistent_records.sort_values(
        ["userID", "Track", "Day", "time"]
    ).head(40).to_string(index=False)
)
# ------------------------------------------
# 8. EXACT DUPLICATES WITHIN INCONSISTENT GROUPS
# ------------------------------------------

inconsistent_exact_duplicates = inconsistent_records[
    inconsistent_records.duplicated(keep=False)
]

print("\nEXACT DUPLICATES WITHIN INCONSISTENT GROUPS")

print("\nRows involved in exact duplicates:")
print(len(inconsistent_exact_duplicates))

print("\nAdditional duplicate rows:")
print(inconsistent_records.duplicated().sum())

print("\nSample of exact duplicates:")
print(
    inconsistent_exact_duplicates.head(20).to_string(index=False)
)
# ------------------------------------------
# 9. EXACT DUPLICATES OUTSIDE INCONSISTENT GROUPS
# ------------------------------------------

all_exact_duplicates = df[df.duplicated(keep=False)]

print("\nEXACT DUPLICATES OUTSIDE INCONSISTENT GROUPS")

print("\nAdditional duplicates in the full dataset:")
print(df.duplicated().sum())

print("\nAdditional duplicates inside inconsistent groups:")
print(inconsistent_records.duplicated().sum())

print("\nAdditional duplicates outside inconsistent groups:")
print(
    df.duplicated().sum()
    - inconsistent_records.duplicated().sum()
)
# ------------------------------------------
# 10. ANALYZE EXACT DUPLICATE GROUPS
# ------------------------------------------

duplicate_groups = (
    df.groupby(list(df.columns), dropna=False)
    .size()
    .reset_index(name="copies")
)

duplicate_groups = duplicate_groups[
    duplicate_groups["copies"] > 1
]

print("\nEXACT DUPLICATE GROUP ANALYSIS")

print("\nNumber of duplicate groups:")
print(len(duplicate_groups))

print("\nTotal rows involved:")
print(duplicate_groups["copies"].sum())

print("\nAdditional duplicate rows:")
print((duplicate_groups["copies"] - 1).sum())

print("\nMaximum repetitions of a single record:")
print(duplicate_groups["copies"].max())

print("\nMost repeated records:")
print(
    duplicate_groups.sort_values(
        "copies", ascending=False
    ).head(10).to_string(index=False)
)
# ------------------------------------------
# 11. DUPLICATE FREQUENCY DISTRIBUTION
# ------------------------------------------

duplicate_frequency = (
    duplicate_groups["copies"]
    .value_counts()
    .sort_index()
)

print("\nDUPLICATE FREQUENCY DISTRIBUTION")

print(duplicate_frequency)

print("\nTOTAL DUPLICATE GROUPS:")
print(duplicate_frequency.sum())
# ------------------------------------------
# 12. MISSING VALUES IN EXACT DUPLICATE GROUPS
# ------------------------------------------

print("\nMISSING VALUES IN EXACT DUPLICATE GROUPS")

columns_to_check = ["Track", "artist", "genre"]

for column in columns_to_check:

    missing_groups = duplicate_groups[
        duplicate_groups[column].isna()
    ]

    print(f"\nGroups with missing {column}:")
    print(len(missing_groups))

    print(f"Rows involved with missing {column}:")
    print(missing_groups["copies"].sum())
    # ------------------------------------------
# 13. MULTIPLE MISSING VALUES IN DUPLICATE GROUPS
# ------------------------------------------

duplicate_groups["missing_columns"] = (
    duplicate_groups[["Track", "artist", "genre"]]
    .isna()
    .sum(axis=1)
)

print("\nMISSING VALUE COMBINATIONS IN DUPLICATE GROUPS")

print(
    duplicate_groups["missing_columns"]
    .value_counts()
    .sort_index()
)

print("\nGroups with all three columns missing:")

print(
    (duplicate_groups["missing_columns"] == 3).sum()
)
# ------------------------------------------
# 15. EVALUATE EXACT DUPLICATE REMOVAL
# ------------------------------------------

print("\nEXACT DUPLICATE REMOVAL EVALUATION")

# Create a temporary dataset without exact duplicates
df_without_duplicates = df_clean.drop_duplicates()

print("\nOriginal number of rows:")
print(len(df_clean))

print("\nRows after removing exact duplicates:")
print(len(df_without_duplicates))

print("\nRows that would be removed:")
print(len(df_clean) - len(df_without_duplicates))

print("\nOriginal dataset shape:")
print(df_clean.shape)

print("\nDataset shape after duplicate removal:")
print(df_without_duplicates.shape)
# ------------------------------------------
# 16. INVESTIGATE RECORDS WITH ALL THREE
# MUSIC COLUMNS MISSING
# ------------------------------------------

print("\nRECORDS WITH TRACK, ARTIST AND GENRE MISSING")

# Identify duplicate groups where all three columns are missing
fully_missing_groups = duplicate_groups[
    duplicate_groups["missing_columns"] == 3
]

print("\nNumber of groups:")
print(len(fully_missing_groups))

print("\nTotal rows involved:")
print(fully_missing_groups["copies"].sum())

# Review the remaining information
print("\nREMAINING INFORMATION IN THESE GROUPS:")

print(
    fully_missing_groups[
        ["userID", "City", "time", "Day", "copies"]
    ].to_string(index=False)
)
# ------------------------------------------
# 17. INVESTIGATE USERS WITH MISSING MUSIC DATA
# ------------------------------------------

print("\nMISSING MUSIC DATA BY USER")

missing_data_by_user = (
    fully_missing_groups
    .groupby("userID")
    .agg(
        number_of_groups=("copies", "size"),
        total_rows=("copies", "sum"),
        different_days=("Day", "nunique"),
        different_times=("time", "nunique")
    )
    .reset_index()
    .sort_values("total_rows", ascending=False)
)

print(missing_data_by_user.to_string(index=False))

print("\nTOTAL USERS:")
print(missing_data_by_user["userID"].nunique())

print("\nDUPLICATE FREQUENCY:")
print(fully_missing_groups["copies"].value_counts().sort_index())
# ------------------------------------------
# 18. COMPARE USERS WITH COMPLETE RECORDS
# ------------------------------------------

affected_users = missing_data_by_user["userID"]

user_records = df[
    df["userID"].isin(affected_users)
]

print("\nRECORDS FROM AFFECTED USERS")

user_comparison = (
    user_records
    .groupby("userID")
    .agg(
        total_records=("userID", "size"),
        missing_track=("Track", lambda x: x.isna().sum()),
        missing_artist=("artist", lambda x: x.isna().sum()),
        missing_genre=("genre", lambda x: x.isna().sum())
    )
    .reset_index()
)

print(user_comparison.to_string(index=False))
# ------------------------------------------
# 19. MISSING MUSIC DATA BY USER
# ------------------------------------------

user_missing_analysis = (
    df.groupby("userID")
    .agg(
        total_records=("userID", "size"),
        missing_track=("Track", lambda x: x.isna().sum()),
        missing_artist=("artist", lambda x: x.isna().sum()),
        missing_genre=("genre", lambda x: x.isna().sum())
    )
    .reset_index()
)

user_missing_analysis["missing_music_percentage"] = (
    user_missing_analysis["missing_track"] /
    user_missing_analysis["total_records"] * 100
)

user_missing_analysis = user_missing_analysis.sort_values(
    "missing_music_percentage",
    ascending=False
)

print("\nTOP 20 USERS WITH MOST MISSING MUSIC DATA")

print(
    user_missing_analysis.head(20).to_string(index=False)
)

print("\nUSERS WITH 100% MISSING TRACK DATA:")

print(
    (user_missing_analysis["missing_music_percentage"] == 100).sum()
)
# ------------------------------------------
# 20. CLASSIFY MISSING MUSIC DATA PATTERNS
# ------------------------------------------

user_missing_analysis["missing_pattern"] = (
    user_missing_analysis.apply(
        lambda row: (
            ("Track, " if row["missing_track"] == row["total_records"] else "") +
            ("artist, " if row["missing_artist"] == row["total_records"] else "") +
            ("genre, " if row["missing_genre"] == row["total_records"] else "")
        ).rstrip(", ") or "No columns completely missing",
        axis=1
    )
)

print("\nMISSING MUSIC DATA PATTERNS BY USER")

pattern_summary = (
    user_missing_analysis
    .groupby("missing_pattern")
    .agg(
        number_of_users=("userID", "count"),
        total_records=("total_records", "sum")
    )
    .reset_index()
    .sort_values("number_of_users", ascending=False)
)

print(pattern_summary.to_string(index=False))

print("\nTOTAL USERS CLASSIFIED:")
print(pattern_summary["number_of_users"].sum())
# ------------------------------------------
# 21. CLASSIFY MISSING VALUES BY RECORD
# ------------------------------------------

print("\nMISSING MUSIC DATA PATTERNS BY RECORD")

# Identify missing values in each row
df_clean["missing_pattern"] = (
    df_clean[["Track", "artist", "genre"]]
    .isna()
    .apply(
        lambda row: ", ".join(
            row.index[row].tolist()
        ) if row.any() else "No missing values",
        axis=1
    )
)

# Count records by missing data pattern
record_pattern_summary = (
    df_clean["missing_pattern"]
    .value_counts()
    .reset_index()
)

record_pattern_summary.columns = [
    "missing_pattern",
    "number_of_records"
]

print(record_pattern_summary.to_string(index=False))

print("\nTOTAL RECORDS CLASSIFIED:")
print(record_pattern_summary["number_of_records"].sum())
# ------------------------------------------
# 22. VALIDATE MISSING VALUES BY COLUMN
# ------------------------------------------

print("\nMISSING VALUES BY COLUMN")

missing_by_column = df[
    ["Track", "artist", "genre"]
].isna().sum()

print(missing_by_column)

print("\nMISSING VALUE PERCENTAGES")

missing_percentage = (
    df[["Track", "artist", "genre"]]
    .isna()
    .mean() * 100
)

print(missing_percentage.round(2))

print("\nTOTAL MISSING CELLS:")
print(missing_by_column.sum())
# ------------------------------------------
# 23. INVESTIGATE DUPLICATES IN RECORDS
# WITH ALL THREE MUSIC COLUMNS MISSING
# ------------------------------------------

print("\nDUPLICATE INVESTIGATION: FULLY MISSING MUSIC DATA")

# Select records where all three music columns are missing
fully_missing_records = df[
    df[["Track", "artist", "genre"]].isna().all(axis=1)
]

print("\nTotal records with all three music columns missing:")
print(len(fully_missing_records))

# Count exact duplicate rows within these records
missing_music_duplicates = fully_missing_records[
    fully_missing_records.duplicated(keep=False)
]

print("\nRows involved in exact duplicate groups:")
print(len(missing_music_duplicates))

# Count additional duplicate rows
print("\nAdditional duplicate rows:")
print(fully_missing_records.duplicated().sum())

# Count unique records
print("\nUnique records:")
print(len(fully_missing_records.drop_duplicates()))
# ------------------------------------------
# 24. ANALYZE UNIQUE RECORDS WITH
# ALL THREE MUSIC COLUMNS MISSING
# ------------------------------------------

print("\nUNIQUE RECORDS WITH MISSING MUSIC DATA")

unique_missing_music = fully_missing_records.drop_duplicates()

print("\nUnique users:")
print(unique_missing_music["userID"].nunique())

print("\nCities:")
print(unique_missing_music["City"].value_counts())

print("\nDays:")
print(unique_missing_music["Day"].value_counts())

print("\nMost common listening times:")
print(unique_missing_music["time"].value_counts().head(10))
# ------------------------------------------
# 25. COMPARE COMPLETE AND INCOMPLETE
# RECORDS BY USER
# ------------------------------------------

print("\nCOMPLETE VS INCOMPLETE RECORDS BY USER")

# Identify users with records missing all three music columns
users_with_missing_music = (
    unique_missing_music["userID"].unique()
)

# Select all records belonging to these users
affected_user_records = df[
    df["userID"].isin(users_with_missing_music)
]

# Classify each record
affected_user_records = affected_user_records.copy()

affected_user_records["music_data_status"] = (
    affected_user_records[
        ["Track", "artist", "genre"]
    ]
    .isna()
    .all(axis=1)
    .map({
        True: "All music data missing",
        False: "At least one music field available"
    })
)

# Summarize records by user
user_activity_comparison = (
    affected_user_records
    .groupby(["userID", "music_data_status"])
    .size()
    .unstack(fill_value=0)
    .reset_index()
)

# Add total records per user
user_activity_comparison["total_records"] = (
    user_activity_comparison
    .drop(columns="userID")
    .sum(axis=1)
)

print("\nUSER ACTIVITY COMPARISON:")
print(user_activity_comparison.head(20).to_string(index=False))

print("\nTOTAL USERS:")
print(len(user_activity_comparison))

print("\nUSERS WITH BOTH TYPES OF RECORDS:")

print(
    (
        (user_activity_comparison["All music data missing"] > 0) &
        (user_activity_comparison["At least one music field available"] > 0)
    ).sum()
)
# ------------------------------------------
# 26. SUMMARIZE USER GROUPS
# ------------------------------------------

print("\nSUMMARY OF USER GROUPS")

user_activity_comparison["user_group"] = (
    user_activity_comparison.apply(
        lambda row: (
            "Mixed records"
            if row["At least one music field available"] > 0
            else "All records missing music data"
        ),
        axis=1
    )
)

group_summary = (
    user_activity_comparison
    .groupby("user_group")
    .agg(
        number_of_users=("userID", "count"),
        total_records=("total_records", "sum"),
        records_without_music=(
            "All music data missing", "sum"
        ),
        records_with_some_music=(
            "At least one music field available", "sum"
        )
    )
    .reset_index()
)

print(group_summary.to_string(index=False))
# ------------------------------------------
# 27. DEFINE DATA CLEANING DECISIONS
# ------------------------------------------

print("\nDATA CLEANING DECISIONS")

cleaning_decisions = {
    "Exact duplicates": (
        "Retain for now. Exact duplicate records may represent "
        "repeated activity, and available information is insufficient "
        "to determine whether they are accidental copies."
    ),

    "Missing music information": (
        "Retain records with missing Track, artist, or genre values. "
        "Available user and activity information may still be useful "
        "for further analysis."
    ),

    "Artist and genre inconsistencies": (
        "Correct only when reliable evidence supports the correction. "
        "Otherwise, retain the original values."
    ),

    "Original dataset": (
        "Preserve the original dataset unchanged. "
        "All cleaning operations will be performed on df_clean."
    )
}

for category, decision in cleaning_decisions.items():
    print(f"\n{category}:")
    print(decision)
# ------------------------------------------
# 28. VALIDATE WORKING DATASET
# ------------------------------------------

print("\nWORKING DATASET VALIDATION")

print("\nDataset shape:")
print(df_clean.shape)

print("\nColumn names:")
print(df_clean.columns.tolist())

print("\nDuplicate rows:")
print(df_clean.duplicated().sum())

print("\nMissing values by column:")
print(df_clean.isna().sum())
# ------------------------------------------
# 29. CREATE FINAL DATASET
# ------------------------------------------

print("\nCREATING FINAL DATASET")

# Create a copy of the working dataset
df_final = df_clean.copy()

print("\nFinal dataset shape:")
print(df_final.shape)

print("\nFinal dataset columns:")
print(df_final.columns.tolist())
# ------------------------------------------
# 30. FINAL DATASET VALIDATION
# ------------------------------------------

print("\nFINAL DATASET VALIDATION")

print("\nOriginal dataset shape:")
print(df.shape)

print("\nFinal dataset shape:")
print(df_final.shape)

print("\nMissing values:")
print(df_final.isna().sum())

print("\nExact duplicate rows:")
print(df_final.duplicated().sum())

print("\nOriginal dataset unchanged:")
print(df.shape == (65079, 7))
# ------------------------------------------
# 30.1. FINAL INTEGRITY CHECKS
# ------------------------------------------
print("\nFINAL INTEGRITY CHECKS")

print("\nFinal dataset matches working dataset:")
print(df_final.equals(df_clean))

print("\nOriginal dataset matches source file:")
df_original_check = pd.read_csv("data/music_project_en.csv")
df_original_check.columns = df_original_check.columns.str.strip()

print(df.equals(df_original_check))
# ------------------------------------------
# 31. EXPORT FINAL DATASET
# ------------------------------------------

output_path = "data/music_project_clean.csv"

df_final.to_csv(output_path, index=False)

print("\nFINAL DATASET EXPORTED SUCCESSFULLY")
print(output_path)
