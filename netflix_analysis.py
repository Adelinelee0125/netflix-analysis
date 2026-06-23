# Importing pandas and matplotlib
import pandas as pd
import matplotlib.pyplot as plt

# Read in the Netflix CSV as a DataFrame
netflix_df = pd.read_csv("netflix_data.csv")

# 1. Filter for 1990s movies (1990 to 1999 inclusive)
movies_1990s = netflix_df[
    (netflix_df["release_year"] >= 1990)
    & (netflix_df["release_year"] <= 1999)
    & (netflix_df["type"] == "Movie")
]

# 2. Find the most frequent movie duration as an integer
duration = int(movies_1990s["duration"].mode()[0])

# 3. Filter for short action movies (< 90 minutes)
short_action_movies = movies_1990s[
    (movies_1990s["duration"] < 90)
    & (movies_1990s["genre"].str.contains("Action", case=False, na=False))
]

# Alternative if 'genre' matches "Action" exactly
short_action_movies = movies_1990s[
    (movies_1990s["duration"] < 90) & (movies_1990s["genre"] == "Action")
]

# 4. Count the rows and save to the required variable name
short_movie_count = len(short_action_movies)

# 5. Print the variables to check your results
print(f"duration = {duration}")
print(f"short_movie_count = {short_movie_count}")
