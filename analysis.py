import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
import json
import warnings
warnings.filterwarnings('ignore')

# Set display options
pd.set_option('display.max_columns', None)
pd.set_option('display.width', None)
pd.set_option('display.max_colwidth', 50)

print("="*80)
print("PHASE 1: DATA LOADING & INITIAL EXPLORATION")
print("="*80)

# Load the dataset
print("\n[1.1] Loading dataset...")
df = pd.read_csv('dataframe.csv')

print(f"\nDataset shape: {df.shape}")
print(f"Rows: {df.shape[0]:,}")
print(f"Columns: {df.shape[1]}")

print("\n[1.2] Column names and data types:")
print(df.dtypes)

print("\n[1.3] First 10 rows:")
print(df.head(10))

print("\n[1.4] Basic dataset info:")
print(df.info())

print("\n[1.5] Missing values:")
missing = df.isnull().sum()
missing_pct = (df.isnull().sum() / len(df)) * 100
missing_df = pd.DataFrame({
    'Column': missing.index,
    'Missing_Count': missing.values,
    'Missing_Percentage': missing_pct.values
})
missing_df = missing_df[missing_df['Missing_Count'] > 0].sort_values('Missing_Count', ascending=False)
print(missing_df.to_string(index=False))

print("\n[1.6] Number of unique users:")
print(f"Unique users: {df['user_id'].nunique():,}")

print("\n[1.7] Event type distribution:")
event_counts = df['event_type'].value_counts()
print(event_counts)

print("\n[1.8] Churn status distribution:")
if 'is_churned' in df.columns:
    churn_counts = df['is_churned'].value_counts()
    print(churn_counts)
    print("\nChurn status by unique users:")
    user_churn = df.groupby('user_id')['is_churned'].first().value_counts()
    print(user_churn)
else:
    print("No 'is_churned' column found")

print("\n[1.9] Date range:")
if 'event_date' in df.columns:
    # Convert to datetime first
    df['event_date'] = pd.to_datetime(df['event_date'], errors='coerce')
    df['install_date'] = pd.to_datetime(df['install_date'], errors='coerce')
    print(f"First event: {df['event_date'].min()}")
    print(f"Last event: {df['event_date'].max()}")
    print(f"First install: {df['install_date'].min()}")
    print(f"Last install: {df['install_date'].max()}")
elif 'install_date' in df.columns:
    df['install_date'] = pd.to_datetime(df['install_date'], errors='coerce')
    print(f"First install: {df['install_date'].min()}")
    print(f"Last install: {df['install_date'].max()}")

print("\n[1.10] Events per user distribution:")
events_per_user = df.groupby('user_id').size()
print(f"Mean events per user: {events_per_user.mean():.2f}")
print(f"Median events per user: {events_per_user.median():.2f}")
print(f"Min events per user: {events_per_user.min()}")
print(f"Max events per user: {events_per_user.max()}")
print(f"\nEvents per user quartiles:")
print(events_per_user.describe())

print("\n[1.11] Sample of event_properties (if exists):")
if 'event_properties' in df.columns:
    print(df[df['event_properties'].notna()]['event_properties'].head(10).to_string())

print("\n" + "="*80)
print("Creating visualizations...")
print("="*80)

# Create output directory
import os
os.makedirs('outputs', exist_ok=True)
os.makedirs('outputs/eda_plots', exist_ok=True)

# Visualization 1: Event type distribution
plt.figure(figsize=(14, 8))
event_counts_top = event_counts.head(20)
plt.barh(range(len(event_counts_top)), event_counts_top.values)
plt.yticks(range(len(event_counts_top)), event_counts_top.index)
plt.xlabel('Count')
plt.title('Top 20 Event Types Distribution')
plt.tight_layout()
plt.savefig('outputs/event_distribution.png', dpi=300, bbox_inches='tight')
print("Saved: outputs/event_distribution.png")
plt.close()

# Visualization 2: User segments (if churn status exists)
if 'is_churned' in df.columns:
    plt.figure(figsize=(10, 6))
    user_churn_counts = df.groupby('user_id')['is_churned'].first().value_counts()
    colors = ['#ff6b6b', '#51cf66', '#ffd93d']
    plt.pie(user_churn_counts.values, labels=user_churn_counts.index, autopct='%1.1f%%',
            colors=colors, startangle=90)
    plt.title('User Segments by Churn Status')
    plt.tight_layout()
    plt.savefig('outputs/user_segments.png', dpi=300, bbox_inches='tight')
    print("Saved: outputs/user_segments.png")
    plt.close()

# Visualization 3: Events per user histogram
plt.figure(figsize=(12, 6))
plt.hist(events_per_user, bins=50, edgecolor='black', alpha=0.7)
plt.xlabel('Number of Events')
plt.ylabel('Number of Users')
plt.title('Distribution of Events per User')
plt.axvline(events_per_user.mean(), color='red', linestyle='--', label=f'Mean: {events_per_user.mean():.1f}')
plt.axvline(events_per_user.median(), color='green', linestyle='--', label=f'Median: {events_per_user.median():.1f}')
plt.legend()
plt.tight_layout()
plt.savefig('outputs/events_per_user_histogram.png', dpi=300, bbox_inches='tight')
print("Saved: outputs/events_per_user_histogram.png")
plt.close()

# Save summary statistics
with open('outputs/data_summary.txt', 'w') as f:
    f.write("="*80 + "\n")
    f.write("DATA SUMMARY REPORT\n")
    f.write("="*80 + "\n\n")
    f.write(f"Dataset Shape: {df.shape}\n")
    f.write(f"Total Rows: {df.shape[0]:,}\n")
    f.write(f"Total Columns: {df.shape[1]}\n")
    f.write(f"Unique Users: {df['user_id'].nunique():,}\n\n")

    f.write("Event Type Counts:\n")
    f.write(event_counts.to_string() + "\n\n")

    if 'is_churned' in df.columns:
        f.write("User Churn Status:\n")
        f.write(user_churn.to_string() + "\n\n")

    f.write("Events per User Statistics:\n")
    f.write(events_per_user.describe().to_string() + "\n\n")

    f.write("Missing Values:\n")
    f.write(missing_df.to_string(index=False) + "\n")

print("Saved: outputs/data_summary.txt")

print("\n" + "="*80)
print("PHASE 1 COMPLETE")
print("="*80)
