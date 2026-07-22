import matplotlib.pyplot as plt
import plotly.express as px



def plot_clusters(features, clusters):

    plt.figure(figsize=(10,7))


    plt.scatter(
        features[:,0],
        features[:,1],
        c=clusters,
        alpha=0.6
    )


    plt.xlabel("PCA Component 1")
    plt.ylabel("PCA Component 2")

    plt.title(
        "Netflix Content Segmentation"
    )


    plt.savefig(
        "screenshots/clusters.png"
    )


    plt.close()



def interactive_clusters(features, clusters):


    fig = px.scatter(
        x=features[:,0],
        y=features[:,1],
        color=clusters.astype(str),
        title="Netflix Content Clusters",
        labels={
            "x":"PCA 1",
            "y":"PCA 2"
        }
    )


    fig.write_html(
        "screenshots/interactive_clusters.html"
    )