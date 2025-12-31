import pandas as pd
import numpy as np

df = pd.read_csv("Top Indian Places to Visit.csv")

df.columns = df.columns.str.strip().str.lower()

# Rename Required Columns
df.rename(columns={
    'name': 'place',
    'city': 'city',
    'google review rating': 'rating',
    'number of google review in lakhs': 'popularity',
    'time needed to visit in hrs': 'visit_time'
}, inplace=True)

# Keep Required Columns
df = df[['place', 'city', 'rating', 'popularity', 'visit_time']]

# Handle Missing Values
df['rating'] = df['rating'].fillna(df['rating'].mean())
df['popularity'] = df['popularity'].fillna(df['popularity'].mean())
df['visit_time'] = df['visit_time'].fillna(df['visit_time'].median())

# Normalization Function
def normalize(column):
    return (column - column.min()) / (column.max() - column.min())

# Recommendation Function
def recommend_weekend_getaways(source_city, top_n=5):
    filtered = df[df['city'].str.lower() != source_city.lower()].copy()

    if filtered.empty:
        print("No destinations found for this city.")
        return None

    filtered['rating_score'] = normalize(filtered['rating'])
    filtered['popularity_score'] = normalize(filtered['popularity'])

    # Less visit time = better weekend option
    filtered['visit_time_score'] = 1 - normalize(filtered['visit_time'])

    filtered['final_score'] = (
        0.4 * filtered['rating_score'] +
        0.4 * filtered['popularity_score'] +
        0.2 * filtered['visit_time_score']
    )

    return filtered.sort_values(
        by='final_score',
        ascending=False
    ).head(top_n)[
        ['place', 'city', 'visit_time', 'rating', 'popularity', 'final_score']
    ]

if __name__ == "__main__":
    source_city = input("Enter Source City: ").strip()

    print(f"\nTop Weekend Getaways from {source_city}:\n")
    result = recommend_weekend_getaways(source_city)

    if result is not None:
        print(result)
