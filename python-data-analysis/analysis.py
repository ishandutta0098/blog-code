import pandas as pd

def analyze_data(file_path):
    try:
        df = pd.read_csv(file_path)
        print("Data loaded successfully:")
        print(df.head())

        print("\nBasic statistics:")
        print(df.describe())

        # Example: Calculate the mean of a numeric column (if it exists)
        numeric_cols = df.select_dtypes(include=['number']).columns
        if not numeric_cols.empty:
            for col in numeric_cols:
                print(f"\nMean of {col}: {df[col].mean()}")
        else:
            print("\nNo numeric columns found for mean calculation.")

        # Example: Count unique values in a categorical column (if it exists)
        categorical_cols = df.select_dtypes(include=['object']).columns
        if not categorical_cols.empty:
            for col in categorical_cols:
                print(f"\nUnique values in {col}:")
                print(df[col].value_counts())
        else:
            print("\nNo categorical columns found for unique value counts.")

    except FileNotFoundError:
        print(f"Error: The file {file_path} was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    csv_file_path = "data.csv"
    analyze_data(csv_file_path)