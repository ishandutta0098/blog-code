import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

def load_data(filepath):
    """Loads data from a CSV file."""
    if not os.path.exists(filepath):
        print(f"Error: File not found at {filepath}")
        return None
    return pd.read_csv(filepath)

def perform_analysis(df):
    """Performs basic data analysis."""
    if df is None:
        return

    print("Data Head:")
    print(df.head())
    print("\nData Info:")
    df.info()
    print("\nSummary Statistics:")
    print(df.describe())

    # Average salary by city
    avg_salary_by_city = df.groupby('city')['salary'].mean().sort_values()
    print("\nAverage salary by city:")
    print(avg_salary_by_city)

    return avg_salary_by_city

def create_visualizations(df, avg_salary_by_city):
    """Creates and saves visualizations."""
    if df is None:
        return

    output_dir = 'plots'
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    # Age distribution
    plt.figure(figsize=(10, 6))
    sns.histplot(df['age'], bins=10, kde=True)
    plt.title('Age Distribution')
    plt.xlabel('Age')
    plt.ylabel('Frequency')
    plt.savefig(os.path.join(output_dir, 'age_distribution.png'))
    plt.close()

    # Salary by gender
    plt.figure(figsize=(10, 6))
    sns.boxplot(x='gender', y='salary', data=df)
    plt.title('Salary Distribution by Gender')
    plt.xlabel('Gender')
    plt.ylabel('Salary')
    plt.savefig(os.path.join(output_dir, 'salary_by_gender.png'))
    plt.close()

    # Average salary by city
    if avg_salary_by_city is not None:
        plt.figure(figsize=(10, 6))
        avg_salary_by_city.plot(kind='barh')
        plt.title('Average Salary by City')
        plt.xlabel('Average Salary')
        plt.ylabel('City')
        plt.tight_layout()
        plt.savefig(os.path.join(output_dir, 'avg_salary_by_city.png'))
        plt.close()

    print(f"\nVisualizations saved to the '{output_dir}' directory.")

def main():
    """Main function to run the analysis."""
    filepath = 'data.csv'
    df = load_data(filepath)
    avg_salary_by_city = perform_analysis(df)
    create_visualizations(df, avg_salary_by_city)

if __name__ == '__main__':
    main()
