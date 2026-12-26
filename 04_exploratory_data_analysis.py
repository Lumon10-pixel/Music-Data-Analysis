# ------------------------------------------
# 1. LOAD CLEAN DATASET
# ------------------------------------------

import pandas as pd
import matplotlib.pyplot as plt

import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent
visualizations_folder = project_folder / "visualizations"

visualizations_folder.mkdir(exist_ok=True)

df = pd.read_csv("data/music_project_clean.csv")

print("\nCLEAN DATASET LOADED")

print("\nDataset shape:")
print(df.shape)

print("\nDataset columns:")
print(df.columns.tolist())

print("\nFirst five records:")
print(df.head())
# ------------------------------------------
# 2. DATASET OVERVIEW
# ------------------------------------------

print("\nDATASET INFORMATION")
df.info()

print("\nNUMERICAL SUMMARY")
print(df.describe())

print("\nUNIQUE VALUES BY COLUMN")

for column in df.columns:
    print(f"\n{column}: {df[column].nunique()} unique values")

# ------------------------------------------
# 3. CATEGORICAL VARIABLE DISTRIBUTION
# ------------------------------------------

print("\nRECORDS BY CITY")
print(df["City"].value_counts())

print("\nRECORDS BY DAY")
print(df["Day"].value_counts())

print("\nTOP 10 MUSIC GENRES")
print(df["genre"].value_counts().head(10))

# ------------------------------------------
# 3.1 CATEGORICAL VARIABLE DISTRIBUTION - CHARTS
# ------------------------------------------

# RECORDS BY CITY

city_counts = df["City"].value_counts()

city_counts.plot(
    kind="bar",
    figsize=(8, 5)
)

plt.title("Records by City")
plt.xlabel("City")
plt.ylabel("Number of Records")
plt.xticks(rotation=0)

plt.savefig(
    visualizations_folder / "records_by_city.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close()


# RECORDS BY DAY

day_counts = df["Day"].value_counts()

day_counts.plot(
    kind="bar",
    figsize=(8, 5)
)

plt.title("Records by Day")
plt.xlabel("Day")
plt.ylabel("Number of Records")
plt.xticks(rotation=0)

plt.savefig(
    visualizations_folder / "records_by_day.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close()


# TOP 10 MUSIC GENRES

genre_counts = df["genre"].value_counts().head(10)

genre_counts.plot(
    kind="bar",
    figsize=(10, 6)
)

plt.title("Top 10 Music Genres")
plt.xlabel("Genre")
plt.ylabel("Number of Records")
plt.xticks(rotation=45, ha="right")

plt.savefig(
    visualizations_folder / "top_music_genres.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close()

# ------------------------------------------
# 4. CONVERT TIME COLUMN
# ------------------------------------------

print("\nCONVERTING TIME COLUMN")

df["time"] = pd.to_datetime(
    df["time"],
    format="%H:%M:%S"
)

print("\nUpdated time data type:")
print(df["time"].dtype)

print("\nFirst five time values:")
print(df["time"].head())
# ------------------------------------------
# 5. ANALYZE LISTENING ACTIVITY BY HOUR
# ------------------------------------------

print("\nLISTENING ACTIVITY BY HOUR")

df["hour"] = df["time"].dt.hour

hourly_activity = (
    df["hour"]
    .value_counts()
    .sort_index()
)

print(hourly_activity)
# ------------------------------------------
# 6. LISTENING ACTIVITY BY CITY AND HOUR
# ------------------------------------------

print("\nLISTENING ACTIVITY BY CITY AND HOUR")

city_hour_activity = (
    df.groupby(["City", "hour"])
    .size()
    .reset_index(name="records")
)

print(city_hour_activity.to_string(index=False))

# ------------------------------------------
# 6.1 LISTENING ACTIVITY BY CITY AND HOUR - CHART
# ------------------------------------------

city_hour_pivot = city_hour_activity.pivot(
    index="hour",
    columns="City",
    values="records"
)

city_hour_pivot.plot(
    kind="bar",
    figsize=(10, 6)
)

plt.title("Listening Activity by City and Hour")
plt.xlabel("Hour of the Day")
plt.ylabel("Number of Records")
plt.xticks(rotation=0)
plt.legend(title="City")

chart_path = visualizations_folder / "listening_activity_by_city.png"

plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)

print(f"\nChart saved successfully: {chart_path}")

plt.show()

# ------------------------------------------
# 7. PEAK LISTENING HOUR BY CITY
# ------------------------------------------

print("\nPEAK LISTENING HOUR BY CITY")

peak_hour_by_city = (
    city_hour_activity.loc[
        city_hour_activity.groupby("City")["records"].idxmax()
    ]
    .reset_index(drop=True)
)

print(peak_hour_by_city.to_string(index=False))

# ------------------------------------------
# 8. LISTENING ACTIVITY BY DAY AND HOUR
# ------------------------------------------

print("\nLISTENING ACTIVITY BY DAY AND HOUR")

day_hour_activity = (
    df.groupby(["Day", "hour"])
    .size()
    .unstack(fill_value=0)
)

print(day_hour_activity)

# ------------------------------------------
# 9. TOP 10 ARTISTS
# ------------------------------------------

print("\nTOP 10 ARTISTS")

top_artists = (
    df["artist"]
    .dropna()
    .value_counts()
    .head(10)
)

print(top_artists)

# ------------------------------------------
# 9.1 TOP 10 ARTISTS - CHART
# ------------------------------------------

top_artists.plot(
    kind="bar",
    figsize=(10, 6)
)

plt.title("Top 10 Artists")
plt.xlabel("Artist")
plt.ylabel("Number of Records")
plt.xticks(rotation=45, ha="right")

plt.savefig(
    visualizations_folder / "top_10_artists.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close()

# ------------------------------------------
# 10. TOP 10 MOST FREQUENT TRACKS
# ------------------------------------------

print("\nTOP 10 MOST FREQUENT TRACKS")

top_tracks = (
    df["Track"]
    .dropna()
    .value_counts()
    .head(10)
)

print(top_tracks)

# ------------------------------------------
# 10.1 TOP 10 MOST FREQUENT TRACKS - CHART
# ------------------------------------------

top_tracks.plot(
    kind="bar",
    figsize=(11, 6)
)

plt.title("Top 10 Most Frequent Tracks")
plt.xlabel("Track")
plt.ylabel("Number of Records")
plt.xticks(rotation=45, ha="right")

plt.savefig(
    visualizations_folder / "top_10_tracks.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close()
