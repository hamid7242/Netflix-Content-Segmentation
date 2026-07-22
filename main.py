from src.data_loader import load_dataset
from src.preprocessing import clean_data
from src.utils import create_directories

from src.feature_engineering import create_features
from src.clustering import train_clustering

from src.visualization import plot_clusters, interactive_clusters
from src.cluster_analysis import analyze_clusters


DATA_PATH="data/netflix_titles.csv"



create_directories()



df=load_dataset(
    DATA_PATH
)



df=clean_data(
    df
)



text_features,numerical_features,df=create_features(
    df
)



clusters,reduced_features=train_clustering(
    text_features,
    numerical_features
)



df["cluster"]=clusters



print("\nCluster Distribution")

print(
    df["cluster"].value_counts()
)



df.to_csv(
    "data/netflix_clustered.csv",
    index=False
)


print(
    "\nPART 2 COMPLETED SUCCESSFULLY"
)


# Cluster Analysis

analyze_clusters(df)



# Visualization

plot_clusters(
    reduced_features,
    clusters
)


interactive_clusters(
    reduced_features,
    clusters
)


print(
    "Visualization Completed"
)