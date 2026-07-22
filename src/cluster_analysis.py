import pandas as pd



def analyze_clusters(df):


    print("\n========== CLUSTER ANALYSIS ==========")


    print(
        df.groupby("cluster")
        .size()
    )


    print("\n")


    for cluster in sorted(df.cluster.unique()):


        print("\nCluster:",cluster)


        data=df[
            df.cluster==cluster
        ]


        print(
            "Titles:",
            len(data)
        )


        print(
            "Top Genres:"
        )


        print(
            data["listed_in"]
            .value_counts()
            .head(5)
        )