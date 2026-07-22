import pandas as pd



def find_title_cluster(
        df,
        title
):

    result = df[
        df["title"]
        .str.contains(
            title,
            case=False,
            na=False
        )
    ]


    if len(result)==0:

        return None



    return result.iloc[0]




def recommend_content(
        df,
        cluster_id,
        current_title,
        limit=10
):


    recommendations = df[
        (df["cluster"]==cluster_id)
        &
        (df["title"]!=current_title)
    ]


    recommendations = recommendations.sample(
        min(
            limit,
            len(recommendations)
        ),
        random_state=42
    )


    return recommendations[
        [
            "title",
            "type",
            "release_year",
            "rating",
            "listed_in"
        ]
    ]