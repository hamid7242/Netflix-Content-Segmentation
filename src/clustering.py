import numpy as np

from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.metrics import silhouette_score

import joblib



def train_clustering(
        text_features,
        numerical_features
):


    print("\nCombining Features...")


    combined_features=np.hstack(
        [
            text_features.toarray(),
            numerical_features
        ]
    )



    print(
        "Final Feature Shape:",
        combined_features.shape
    )



    # PCA Reduction

    pca=PCA(
        n_components=2,
        random_state=42
    )


    reduced_features=pca.fit_transform(
        combined_features
    )


    joblib.dump(
        pca,
        "models/pca.pkl"
    )


    print(
        "PCA Completed"
    )



    # KMeans


    kmeans=KMeans(
        n_clusters=5,
        random_state=42,
        n_init=10
    )


    clusters=kmeans.fit_predict(
        reduced_features
    )



    score=silhouette_score(
        reduced_features,
        clusters
    )


    print(
        "Silhouette Score:",
        score
    )



    joblib.dump(
        kmeans,
        "models/kmeans_model.pkl"
    )


    return clusters,reduced_features