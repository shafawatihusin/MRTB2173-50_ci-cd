
import pandas as pd


def load_and_process_data(
    filepath="data/dataset.csv",
    output_path="data/processed_dataset.csv"
):

    # Step 1: Load original dataset
    df = pd.read_csv(filepath)

    print("ORIGINAL DATASET")
    print("Shape:", df.shape)

    # Step 2: Identify duplicates
    duplicate_count = df.duplicated().sum()

    print("Duplicate records:", duplicate_count)

    # Step 3: Remove duplicates
    df_cleaned = df.drop_duplicates()

    print("\nCLEANED DATASET")
    print("Shape:", df_cleaned.shape)

    # Step 4: Save cleaned dataset
    df_cleaned.to_csv(output_path, index=False)

    print("\nProcessed dataset saved successfully!")

    return df_cleaned


# Execute program
if __name__ == "__main__":

    load_and_process_data()
