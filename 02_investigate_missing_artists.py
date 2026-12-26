# ==========================================
# PROJECT: MUSIC DATA ANALYSIS
# STAGE 2: INVESTIGATE MISSING ARTISTS
# ==========================================

import pandas as pd

# ------------------------------------------
# 1. LOAD AND PREPARE DATA
# ------------------------------------------

df = pd.read_csv("data/music_project_en.csv")

# Clean column names
df.columns = df.columns.str.strip()


# ------------------------------------------
# 2. INVESTIGATE MISSING ARTISTS
# ------------------------------------------

missing_artists = df[df["artist"].isna()]

# Keep records where track is available
missing_artist_with_track = missing_artists[
    missing_artists["Track"].notna()
]

print("MISSING ARTISTS INVESTIGATION")

print("\nRecords without artist:")
print(len(missing_artists))

print("\nRecords without artist but with track:")
print(len(missing_artist_with_track))

print("\nSAMPLE RECORDS")
print(
    missing_artist_with_track[
        ["Track", "genre", "City"]
    ].head(10)
)

# Records missing both artist and track
missing_both = df[
    df["artist"].isna() & df["Track"].isna()
]

print("\nRECORDS WITHOUT ARTIST AND TRACK")
print(len(missing_both))


# ------------------------------------------
# 3. FIND TRACKS WITH KNOWN ARTISTS
# ------------------------------------------

known_artist_tracks = df[
    df["artist"].notna() & df["Track"].notna()
]

# Count unique artists associated with each track
track_artist_counts = (
    known_artist_tracks
    .groupby("Track")["artist"]
    .nunique()
)

# Find tracks associated with multiple artists
multiple_artist_tracks = track_artist_counts[
    track_artist_counts > 1
]

print("\nTRACKS ASSOCIATED WITH MULTIPLE ARTISTS")
print(len(multiple_artist_tracks))
print(multiple_artist_tracks.head(10))


# ------------------------------------------
# 4. ANALYZE MISSING ARTIST MATCHES
# ------------------------------------------

missing_track_analysis = missing_artist_with_track[
    ["Track"]
].merge(
    track_artist_counts.rename("known_artist_count"),
    left_on="Track",
    right_index=True,
    how="left"
)

missing_track_analysis["known_artist_count"] = (
    missing_track_analysis["known_artist_count"]
    .fillna(0)
    .astype(int)
)

print("\nMISSING ARTIST MATCH ANALYSIS")

print("\nRecords with no known artist:")
print(
    (missing_track_analysis["known_artist_count"] == 0).sum()
)

print("\nRecords with one known artist:")
print(
    (missing_track_analysis["known_artist_count"] == 1).sum()
)

print("\nRecords with multiple known artists:")
print(
    (missing_track_analysis["known_artist_count"] > 1).sum()
)


# ------------------------------------------
# 5. IDENTIFY SINGLE ARTIST MATCHES
# ------------------------------------------

single_artist_matches = missing_track_analysis[
    missing_track_analysis["known_artist_count"] == 1
]

unique_track_artist = known_artist_tracks[
    ["Track", "artist"]
].drop_duplicates()

single_artist_matches = single_artist_matches.merge(
    unique_track_artist,
    on="Track",
    how="left"
)

print("\nSINGLE ARTIST MATCHES WITH ARTIST NAME")
print(single_artist_matches.head(20))


# ------------------------------------------
# 6. INVESTIGATE MATCHES USING TRACK + GENRE
# ------------------------------------------

known_track_genre = known_artist_tracks[
    ["Track", "genre", "artist"]
].drop_duplicates()

missing_track_genre = missing_artist_with_track[
    ["Track", "genre"]
].merge(
    known_track_genre,
    on=["Track", "genre"],
    how="left"
)

# Count unique artists for each Track-Genre combination
genre_match_counts = (
    missing_track_genre
    .groupby(["Track", "genre"], dropna=False)["artist"]
    .nunique()
)

print("\nMATCHES USING TRACK AND GENRE")

print(
    "\nUnique Track-Genre combinations:",
    len(genre_match_counts)
)

print(
    "\nCombinations without artist match:",
    (genre_match_counts == 0).sum()
)

print(
    "\nCombinations with one artist:",
    (genre_match_counts == 1).sum()
)

print(
    "\nCombinations with multiple artists:",
    (genre_match_counts > 1).sum()
)
# Review Track-Genre combinations with one known artist

single_genre_matches = genre_match_counts[
    genre_match_counts == 1
].reset_index()

print("\nSINGLE ARTIST MATCHES USING TRACK + GENRE")
print(single_genre_matches.head(20))
# ------------------------------------------
# 7. GET ARTIST NAMES FOR SINGLE MATCHES
# ------------------------------------------

# Identify Track-Genre combinations with one artist
single_genre_matches = genre_match_counts[
    genre_match_counts == 1
].reset_index()[["Track", "genre"]]

# Retrieve the corresponding artist names
single_genre_matches = single_genre_matches.merge(
    known_track_genre,
    on=["Track", "genre"],
    how="left"
)

# Remove duplicate combinations
single_genre_matches = single_genre_matches.drop_duplicates(
    subset=["Track", "genre"]
)

print("\nSINGLE ARTIST MATCHES WITH ARTIST NAMES")
print(single_genre_matches.head(20))
# ------------------------------------------
# 8. COUNT MISSING RECORDS WITH SINGLE ARTIST MATCH
# ------------------------------------------

# Keep only the columns we need from the original records
missing_records_for_matching = missing_artist_with_track[
    ["Track", "genre", "City", "Day"]
]

# Merge missing records with single artist candidates
validated_candidates = missing_records_for_matching.merge(
    single_genre_matches,
    on=["Track", "genre"],
    how="inner"
)

print("\nMISSING RECORDS WITH SINGLE ARTIST CANDIDATE")

print("\nTotal records:")
print(len(validated_candidates))

print("\nNumber of unique tracks:")
print(validated_candidates["Track"].nunique())

print("\nNumber of unique artists:")
print(validated_candidates["artist"].nunique())

print("\nSAMPLE OF CANDIDATE RECORDS")
print(
    validated_candidates[
        ["Track", "genre", "artist", "City", "Day"]
    ].head(20)
)
# ------------------------------------------
# 9. INVESTIGATE REPEATED CANDIDATE TRACKS
# ------------------------------------------

candidate_track_counts = (
    validated_candidates
    .groupby("Track")
    .size()
    .sort_values(ascending=False)
)

print("\nMOST REPEATED CANDIDATE TRACKS")
print(candidate_track_counts.head(15))

print("\nCANDIDATE RECORDS WITH DIFFERENT GENRES")
print(
    validated_candidates[
        validated_candidates.duplicated(
            subset=["Track"],
            keep=False
        )
    ].sort_values("Track").head(20)
)
# ------------------------------------------
# 10. VALIDATE CANDIDATE CONSISTENCY
# ------------------------------------------

candidate_consistency = (
    validated_candidates
    .groupby(["Track", "genre"])["artist"]
    .nunique()
)

print("\nCANDIDATE CONSISTENCY CHECK")

print(
    "Combinations with one artist:",
    (candidate_consistency == 1).sum()
)

print(
    "Combinations with multiple artists:",
    (candidate_consistency > 1).sum()
)

print(
    "Total combinations:",
    len(candidate_consistency)
)