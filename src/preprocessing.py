import pandas as pd



def clean_data(df):


    df=df.copy()


    print("\nBefore Cleaning")
    print(df.isnull().sum())


    # Missing values

    text_columns=[
        "director",
        "cast",
        "country",
        "rating",
        "duration",
        "date_added"
    ]


    for col in text_columns:

        if col in df.columns:

            df[col]=df[col].fillna(
                "Unknown"
            )


    # Remove duplicates

    df.drop_duplicates(
        inplace=True
    )


    print("\nAfter Cleaning")

    print(df.isnull().sum())


    return df