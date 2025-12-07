import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

print("="*80)
print("FIXING VISUALIZATIONS - CORRECTED FOR DATA CHARACTERISTICS")
print("="*80)

# Load data
df = pd.read_csv('outputs/user_features_engineered.csv')
df_analysis = df[df['churn_status'].isin(['churned', 'retained'])].copy()

print(f"\nData characteristic: {(df['days_active']==1).sum()}/{len(df)} users have exactly 1 day active")
print("This means the dataset is a single-day snapshot for most users.")
print("\nFocusing on metrics that actually vary...\n")

# Create corrected visualizations
import os
os.makedirs('outputs/eda_plots_corrected', exist_ok=True)

print("[1] Creating corrected engagement comparison...")

# Use metrics that actually vary
fig, axes = plt.subplots(2, 2, figsize=(15, 12))

# Total messages (varies!)
sns.boxplot(data=df_analysis, x='churn_status', y='total_messages',
            ax=axes[0, 0], palette=['#ff6b6b', '#51cf66'])
axes[0, 0].set_title('Total Messages Sent', fontsize=12, fontweight='bold')
axes[0, 0].set_ylabel('Message Count')

# Total sessions (varies!)
sns.boxplot(data=df_analysis, x='churn_status', y='total_sessions',
            ax=axes[0, 1], palette=['#ff6b6b', '#51cf66'])
axes[0, 1].set_title('Total Sessions', fontsize=12, fontweight='bold')
axes[0, 1].set_ylabel('Session Count')

# Messages per session (varies!)
sns.boxplot(data=df_analysis, x='churn_status', y='messages_per_session',
            ax=axes[1, 0], palette=['#ff6b6b', '#51cf66'])
axes[1, 0].set_title('Messages Per Session', fontsize=12, fontweight='bold')
axes[1, 0].set_ylabel('Messages/Session')

# Total responses (varies!)
sns.boxplot(data=df_analysis, x='churn_status', y='total_responses',
            ax=axes[1, 1], palette=['#ff6b6b', '#51cf66'])
axes[1, 1].set_title('Total Responses Received', fontsize=12, fontweight='bold')
axes[1, 1].set_ylabel('Response Count')

plt.tight_layout()
plt.savefig('outputs/eda_plots_corrected/engagement_comparison_boxplots.png', dpi=300, bbox_inches='tight')
print("Saved: outputs/eda_plots_corrected/engagement_comparison_boxplots.png")
plt.close()

print("[2] Creating corrected early behavior comparison...")

fig, axes = plt.subplots(1, 3, figsize=(18, 5))

# Early messages (varies!)
sns.boxplot(data=df_analysis, x='churn_status', y='early_messages',
            ax=axes[0], palette=['#ff6b6b', '#51cf66'])
axes[0].set_title('Early Messages (First 7 Days)', fontsize=12, fontweight='bold')
axes[0].set_ylabel('Message Count')

# Early sessions (varies!)
sns.boxplot(data=df_analysis, x='churn_status', y='early_sessions',
            ax=axes[1], palette=['#ff6b6b', '#51cf66'])
axes[1].set_title('Early Sessions (First 7 Days)', fontsize=12, fontweight='bold')
axes[1].set_ylabel('Session Count')

# Time to first message (varies!)
data_with_time = df_analysis[df_analysis['time_to_first_message_hours'].notna() &
                               (df_analysis['time_to_first_message_hours'] < 24)]  # Cap at 24h for better viz
sns.boxplot(data=data_with_time, x='churn_status', y='time_to_first_message_hours',
            ax=axes[2], palette=['#ff6b6b', '#51cf66'])
axes[2].set_title('Time to First Message (Hours)', fontsize=12, fontweight='bold')
axes[2].set_ylabel('Hours')

plt.tight_layout()
plt.savefig('outputs/eda_plots_corrected/early_behavior_comparison.png', dpi=300, bbox_inches='tight')
print("Saved: outputs/eda_plots_corrected/early_behavior_comparison.png")
plt.close()

print("[3] Creating corrected error analysis...")

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Error count (varies!)
sns.boxplot(data=df_analysis, x='churn_status', y='error_count',
            ax=axes[0], palette=['#ff6b6b', '#51cf66'])
axes[0].set_title('Error Count', fontsize=12, fontweight='bold')
axes[0].set_ylabel('Error Count')
axes[0].set_xlabel('Churn Status')

# Error rate (varies!)
sns.boxplot(data=df_analysis, x='churn_status', y='error_rate',
            ax=axes[1], palette=['#ff6b6b', '#51cf66'])
axes[1].set_title('Error Rate', fontsize=12, fontweight='bold')
axes[1].set_ylabel('Error Rate (0-1)')
axes[1].set_xlabel('Churn Status')

plt.tight_layout()
plt.savefig('outputs/eda_plots_corrected/error_count_by_churn.png', dpi=300, bbox_inches='tight')
print("Saved: outputs/eda_plots_corrected/error_count_by_churn.png")
plt.close()

print("[4] Creating corrected engagement scatter plot...")

plt.figure(figsize=(12, 7))
churned = df_analysis[df_analysis['churn_status'] == 'churned']
retained = df_analysis[df_analysis['churn_status'] == 'retained']

# Use total_messages vs total_sessions (both vary!)
plt.scatter(churned['total_sessions'], churned['total_messages'],
            alpha=0.5, label='Churned', color='#ff6b6b', s=30)
plt.scatter(retained['total_sessions'], retained['total_messages'],
            alpha=0.5, label='Retained', color='#51cf66', s=30)

plt.xlabel('Total Sessions', fontsize=12)
plt.ylabel('Total Messages', fontsize=12)
plt.title('Engagement Pattern: Sessions vs Messages', fontsize=14, fontweight='bold')
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('outputs/eda_plots_corrected/engagement_scatter.png', dpi=300, bbox_inches='tight')
print("Saved: outputs/eda_plots_corrected/engagement_scatter.png")
plt.close()

print("[5] Creating summary comparison bar chart...")

# Calculate means for key varying metrics
metrics = ['total_messages', 'total_sessions', 'messages_per_session',
           'error_count', 'error_rate', 'total_likes', 'total_dislikes']

comparison_data = []
for metric in metrics:
    churned_mean = df_analysis[df_analysis['churn_status']=='churned'][metric].mean()
    retained_mean = df_analysis[df_analysis['churn_status']=='retained'][metric].mean()
    comparison_data.append({
        'Metric': metric.replace('_', ' ').title(),
        'Churned': churned_mean,
        'Retained': retained_mean
    })

comp_df = pd.DataFrame(comparison_data)

fig, ax = plt.subplots(figsize=(14, 8))
x = np.arange(len(comp_df))
width = 0.35

bars1 = ax.bar(x - width/2, comp_df['Churned'], width, label='Churned', color='#ff6b6b', alpha=0.8)
bars2 = ax.bar(x + width/2, comp_df['Retained'], width, label='Retained', color='#51cf66', alpha=0.8)

ax.set_xlabel('Metrics', fontsize=12)
ax.set_ylabel('Average Value', fontsize=12)
ax.set_title('Key Metrics Comparison: Churned vs Retained Users', fontsize=14, fontweight='bold')
ax.set_xticks(x)
ax.set_xticklabels(comp_df['Metric'], rotation=45, ha='right')
ax.legend()
ax.grid(True, alpha=0.3, axis='y')

plt.tight_layout()
plt.savefig('outputs/eda_plots_corrected/summary_comparison.png', dpi=300, bbox_inches='tight')
print("Saved: outputs/eda_plots_corrected/summary_comparison.png")
plt.close()

print("\n" + "="*80)
print("CORRECTED VISUALIZATIONS COMPLETE")
print("="*80)
print("\nKey insight: Dataset represents single-day snapshot of user behavior")
print("Therefore, meaningful metrics are:")
print("  - Total messages (not per day)")
print("  - Total sessions")
print("  - Messages per session")
print("  - Error counts and rates")
print("  - Feature usage (binary)")
print("\nCorrected visualizations saved in: outputs/eda_plots_corrected/")
