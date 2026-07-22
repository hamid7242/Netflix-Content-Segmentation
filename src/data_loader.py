import pandas as pd


def load_dataset(path):

    print("="*60)
    print("NETFLIX CONTENT SEGMENTATION")
    print("="*60)


    df = pd.read_csv(path)


    print("\nDataset Loaded Successfully")

    print("\nShape:")
    print(df.shape)


    print("\nColumns:")
    print(df.columns.tolist())


    return df