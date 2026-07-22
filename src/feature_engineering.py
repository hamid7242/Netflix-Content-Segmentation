import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import StandardScaler
import joblib



def create_features(df):

    df=df.copy()


    print("\nStarting Feature Engineering...")


    # -----------------------------
    # Duration Processing
    # -----------------------------

    df["duration_value"] = (
        df["duration"]
        .str.extract(r'(\d+)')
        .astype(float)
    )


    # -----------------------------
    # Text Feature
    # Combine genres + type + rating
    # -----------------------------


    df["content_features"] = (
        df["listed_in"].astype(str)
        + " "
        + df["type"].astype(str)
        + " "
        + df["rating"].astype(str)
    )


    # -----------------------------
    # TF-IDF Vectorization
    # -----------------------------


    vectorizer = TfidfVectorizer(
        stop_words="english",
        max_features=500
    )


    text_features = vectorizer.fit_transform(
        df["content_features"]
    )


    print(
        "Text Features Shape:",
        text_features.shape
    )


    joblib.dump(
        vectorizer,
        "models/tfidf_vectorizer.pkl"
    )



    # -----------------------------
    # Numerical Features
    # -----------------------------


    numerical_features=df[
        [
            "release_year",
            "duration_value"
        ]
    ]


    scaler=StandardScaler()


    scaled_features=scaler.fit_transform(
        numerical_features
    )


    joblib.dump(
        scaler,
        "models/scaler.pkl"
    )



    return text_features, scaled_features, df