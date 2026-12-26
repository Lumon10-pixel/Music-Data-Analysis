Missing Artist Investigation

Objective

Investigate missing artist values and determine whether existing dataset information can help identify potential artist matches.

Initial Findings

Total records missing artist: 7,567

Records missing both artist and track: 1,343

Records missing artist but containing a track title: 6,224

Investigation Methods

Identified tracks associated with known artists.

Counted unique artists associated with each track title.

Investigated ambiguous track titles.

Added genre as a second matching criterion.

Retrieved artist names for unique Track-Genre matches.

Evaluated the consistency of the candidate matches.

Results

321 missing records had a single artist candidate based on Track and genre.

These records represented 228 unique Track-Genre combinations.

No combinations had multiple artist candidates in the final candidate dataset.

Data Quality Considerations

A unique Track-Genre match does not guarantee that the artist is correct. Different songs may share the same title and genre.

Therefore, candidate artists will not be automatically assigned to the original dataset.

Conclusion

The investigation identified 321 records with potential artist matches. However, without an additional reliable identifier or external validation, these matches cannot be considered confirmed.

Records without sufficient evidence will retain their missing artist values (NaN) to avoid introducing inaccurate information.

