import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

print("="*80)
print("FIXING MISLEADING LABELS - CLARIFYING SINGLE-DAY SNAPSHOT")
print("="*80)

df = pd.read_csv('outputs/user_features_engineered.csv')
df_analysis = df[df['churn_status'].isin(['churned', 'retained'])].copy()

import os
os.makedirs('outputs/eda_plots_corrected', exist_ok=True)

print("\n[1] Creating properly labeled engagement comparison...")

fig, axes = plt.subplots(2, 2, figsize=(15, 12))

# Total messages
sns.boxplot(data=df_analysis, x='churn_status', y='total_messages',
            ax=axes[0, 0], palette=['#ff6b6b', '#51cf66'])
axes[0, 0].set_title('Total Messages Sent\n(in snapshot period)', fontsize=12, fontweight='bold')
axes[0, 0].set_ylabel('Message Count')
axes[0, 0].set_xlabel('Churn Status')

# Total sessions
sns.boxplot(data=df_analysis, x='churn_status', y='total_sessions',
            ax=axes[0, 1], palette=['#ff6b6b', '#51cf66'])
axes[0, 1].set_title('Total Sessions\n(in snapshot period)', fontsize=12, fontweight='bold')
axes[0, 1].set_ylabel('Session Count')
axes[0, 1].set_xlabel('Churn Status')

# Messages per session
sns.boxplot(data=df_analysis, x='churn_status', y='messages_per_session',
            ax=axes[1, 0], palette=['#ff6b6b', '#51cf66'])
axes[1, 0].set_title('Average Messages Per Session\n(engagement intensity)', fontsize=12, fontweight='bold')
axes[1, 0].set_ylabel('Messages/Session')
axes[1, 0].set_xlabel('Churn Status')

# Total responses
sns.boxplot(data=df_analysis, x='churn_status', y='total_responses',
            ax=axes[1, 1], palette=['#ff6b6b', '#51cf66'])
axes[1, 1].set_title('Total AI Responses Received\n(in snapshot period)', fontsize=12, fontweight='bold')
axes[1, 1].set_ylabel('Response Count')
axes[1, 1].set_xlabel('Churn Status')

plt.suptitle('Engagement Comparison: Churned vs Retained Users\n(Single-day snapshot data)',
             fontsize=14, fontweight='bold', y=1.00)
plt.tight_layout()
plt.savefig('outputs/eda_plots_corrected/engagement_comparison_boxplots.png', dpi=300, bbox_inches='tight')
print("Saved: outputs/eda_plots_corrected/engagement_comparison_boxplots.png")
plt.close()

print("[2] Removing misleading 'Early Behavior' chart...")
print("    (It's identical to total behavior since dataset is single-day snapshot)")

print("[3] Creating alternative: Engagement Quality comparison...")

fig, axes = plt.subplots(1, 3, figsize=(18, 5))

# Messages per session (quality metric)
sns.boxplot(data=df_analysis, x='churn_status', y='messages_per_session',
            ax=axes[0], palette=['#ff6b6b', '#51cf66'])
axes[0].set_title('Messages Per Session\n(Engagement Depth)', fontsize=12, fontweight='bold')
axes[0].set_ylabel('Messages/Session')
axes[0].set_xlabel('Churn Status')

# Net feedback score
sns.boxplot(data=df_analysis, x='churn_status', y='net_feedback_score',
            ax=axes[1], palette=['#ff6b6b', '#51cf66'])
axes[1].set_title('Net Feedback Score\n(Likes - Dislikes)', fontsize=12, fontweight='bold')
axes[1].set_ylabel('Feedback Score')
axes[1].set_xlabel('Churn Status')

# Session count
sns.boxplot(data=df_analysis, x='churn_status', y='total_sessions',
            ax=axes[2], palette=['#ff6b6b', '#51cf66'])
axes[2].set_title('Number of Sessions\n(Engagement Frequency)', fontsize=12, fontweight='bold')
axes[2].set_ylabel('Session Count')
axes[2].set_xlabel('Churn Status')

plt.suptitle('Engagement Quality Metrics: Churned vs Retained',
             fontsize=14, fontweight='bold', y=1.00)
plt.tight_layout()
plt.savefig('outputs/eda_plots_corrected/engagement_quality_comparison.png', dpi=300, bbox_inches='tight')
print("Saved: outputs/eda_plots_corrected/engagement_quality_comparison.png")
plt.close()

print("[4] Creating clear summary with proper context...")

metrics = {
    'Total Messages': ('total_messages', 'count'),
    'Total Sessions': ('total_sessions', 'count'),
    'Messages/Session': ('messages_per_session', 'average'),
    'Error Count': ('error_count', 'count'),
    'Error Rate': ('error_rate', 'percentage'),
    'Feedback Score': ('net_feedback_score', 'score')
}

comparison_data = []
for label, (metric, unit) in metrics.items():
    churned_mean = df_analysis[df_analysis['churn_status']=='churned'][metric].mean()
    retained_mean = df_analysis[df_analysis['churn_status']=='retained'][metric].mean()
    comparison_data.append({
        'Metric': label,
        'Churned': churned_mean,
        'Retained': retained_mean,
        'Unit': unit
    })

comp_df = pd.DataFrame(comparison_data)

fig, ax = plt.subplots(figsize=(14, 8))
x = np.arange(len(comp_df))
width = 0.35

bars1 = ax.bar(x - width/2, comp_df['Churned'], width, label='Churned',
               color='#ff6b6b', alpha=0.8, edgecolor='black')
bars2 = ax.bar(x + width/2, comp_df['Retained'], width, label='Retained',
               color='#51cf66', alpha=0.8, edgecolor='black')

# Add value labels on bars
for bars in [bars1, bars2]:
    for bar in bars:
        height = bar.get_height()
        if height > 0:
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{height:.1f}',
                   ha='center', va='bottom', fontsize=9)

ax.set_xlabel('Metrics', fontsize=12, fontweight='bold')
ax.set_ylabel('Average Value', fontsize=12, fontweight='bold')
ax.set_title('Key Behavioral Metrics: Churned vs Retained Users\n(Based on single-day snapshot data)',
             fontsize=14, fontweight='bold')
ax.set_xticks(x)
ax.set_xticklabels(comp_df['Metric'], rotation=45, ha='right')
ax.legend(fontsize=11)
ax.grid(True, alpha=0.3, axis='y')

plt.tight_layout()
plt.savefig('outputs/eda_plots_corrected/summary_comparison.png', dpi=300, bbox_inches='tight')
print("Saved: outputs/eda_plots_corrected/summary_comparison.png")
plt.close()

print("\n[5] Creating data context note on plots...")

# Error analysis with proper labels
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

sns.boxplot(data=df_analysis, x='churn_status', y='error_count',
            ax=axes[0], palette=['#ff6b6b', '#51cf66'])
axes[0].set_title('Error Count\n(errors in snapshot period)', fontsize=12, fontweight='bold')
axes[0].set_ylabel('Number of Errors')
axes[0].set_xlabel('Churn Status')

sns.boxplot(data=df_analysis, x='churn_status', y='error_rate',
            ax=axes[1], palette=['#ff6b6b', '#51cf66'])
axes[1].set_title('Error Rate\n(errors per message)', fontsize=12, fontweight='bold')
axes[1].set_ylabel('Error Rate (0-1)')
axes[1].set_xlabel('Churn Status')

plt.suptitle('Error Analysis: Churned vs Retained Users',
             fontsize=14, fontweight='bold', y=1.00)
plt.tight_layout()
plt.savefig('outputs/eda_plots_corrected/error_count_by_churn.png', dpi=300, bbox_inches='tight')
print("Saved: outputs/eda_plots_corrected/error_count_by_churn.png")
plt.close()

print("\n" + "="*80)
print("LABELS CORRECTED")
print("="*80)
print("\nChanges made:")
print("1. Removed misleading 'Early Behavior (First 7 Days)' chart")
print("   - It was identical to total behavior (99.99% of users have 1-day data)")
print("2. Added clarifying subtitles: '(in snapshot period)' or '(single-day snapshot)'")
print("3. Created new 'Engagement Quality' chart instead")
print("4. Updated all chart titles to reflect what data actually represents")
print("\nKey insight: Dataset captures intensity of engagement in snapshot period,")
print("not longitudinal behavior over time. Labels now reflect this accurately.")
