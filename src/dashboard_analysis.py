import pandas as pd


# ==========================================
# Content Type Analysis
# ==========================================

def get_content_statistics(df):

    content_type = (
        df["type"]
        .value_counts()
        .reset_index()
    )

    content_type.columns = [
        "Type",
        "Count"
    ]

    return content_type



# ==========================================
# Top Genres
# ==========================================

def get_top_genres(df, limit=10):

    genres = (
        df["listed_in"]
        .str.split(", ")
        .explode()
        .value_counts()
        .head(limit)
        .reset_index()
    )


    genres.columns = [
        "Genre",
        "Count"
    ]


    return genres



# ==========================================
# Country Analysis
# ==========================================

def get_top_countries(df, limit=10):


    countries = (
        df["country"]
        .str.split(", ")
        .explode()
        .value_counts()
        .head(limit)
        .reset_index()
    )


    countries.columns = [
        "Country",
        "Count"
    ]


    return countries



# ==========================================
# Release Year Analysis
# ==========================================

def get_year_analysis(df):


    years = (
        df["release_year"]
        .value_counts()
        .sort_index()
        .reset_index()
    )


    years.columns = [
        "Year",
        "Count"
    ]


    return years



# ==========================================
# Cluster Summary
# ==========================================

def get_cluster_summary(df):


    summary = (
        df.groupby("cluster")
        .agg(
            Titles=("title","count"),
            Top_Genre=("listed_in",
                       lambda x:
                       x.mode()[0]
                       if len(x)>0 else "Unknown")
        )
        .reset_index()
    )


    return summary 