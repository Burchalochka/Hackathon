import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
import warnings
warnings.filterwarnings('ignore')

# Set style
sns.set_style('whitegrid')
plt.rcParams['figure.figsize'] = (12, 6)

print("="*80)
print("PHASE 3: EXPLORATORY DATA ANALYSIS - CHURNED VS RETAINED")
print("="*80)

# Load user features
print("\n[3.0] Loading user features...")
df = pd.read_csv('outputs/user_features.csv')

# Filter to only churned and retained users (exclude NA for comparison)
df_analysis = df[df['churn_status'].isin(['churned', 'retained'])].copy()

print(f"Total users: {len(df):,}")
print(f"Churned users: {len(df_analysis[df_analysis['churn_status'] == 'churned']):,}")
print(f"Retained users: {len(df_analysis[df_analysis['churn_status'] == 'retained']):,}")
print(f"NA users (excluded from comparison): {len(df[df['churn_status'] == 'NA']):,}")

print("\n[3.1] Segment Summary Statistics...")

# Key metrics to compare
key_metrics = [
    'total_messages', 'days_active', 'messages_per_day', 'sessions_per_week',
    'onboarding_completion_rate', 'time_to_subscription_days',
    'advanced_model_used', 'history_opened', 'error_rate', 'error_count',
    'early_messages', 'early_days_active', 'early_engagement_rate',
    'net_feedback_score', 'paywall_views', 'time_to_complete_onboarding_minutes'
]

# Create comparison table
comparison_data = []
for metric in key_metrics:
    if metric in df_analysis.columns:
        churned_mean = df_analysis[df_analysis['churn_status'] == 'churned'][metric].mean()
        retained_mean = df_analysis[df_analysis['churn_status'] == 'retained'][metric].mean()

        diff = retained_mean - churned_mean
        if churned_mean != 0:
            pct_diff = (diff / churned_mean) * 100
        else:
            pct_diff = 0

        comparison_data.append({
            'Metric': metric,
            'Churned_Mean': churned_mean,
            'Retained_Mean': retained_mean,
            'Difference': diff,
            'Pct_Difference': pct_diff
        })

comparison_df = pd.DataFrame(comparison_data)
comparison_df = comparison_df.sort_values('Pct_Difference', key=abs, ascending=False)

print("\nTop 10 Differences (by % difference):")
print(comparison_df.head(10).to_string(index=False))

# Save full comparison
comparison_df.to_csv('outputs/segment_comparison_statistics.csv', index=False)
print("\nSaved: outputs/segment_comparison_statistics.csv")

print("\n[3.2] Statistical Significance Tests...")

# Perform t-tests for key metrics
test_results = []
for metric in key_metrics:
    if metric in df_analysis.columns:
        churned_data = df_analysis[df_analysis['churn_status'] == 'churned'][metric].dropna()
        retained_data = df_analysis[df_analysis['churn_status'] == 'retained'][metric].dropna()

        if len(churned_data) > 0 and len(retained_data) > 0:
            # Use Mann-Whitney U test (non-parametric)
            statistic, p_value = stats.mannwhitneyu(churned_data, retained_data, alternative='two-sided')

            test_results.append({
                'Metric': metric,
                'Test': 'Mann-Whitney U',
                'Statistic': statistic,
                'P_Value': p_value,
                'Significant_at_0.05': 'Yes' if p_value < 0.05 else 'No'
            })

test_df = pd.DataFrame(test_results)
test_df = test_df.sort_values('P_Value')

print("\nStatistical Test Results (sorted by p-value):")
print(test_df.head(15).to_string(index=False))

test_df.to_csv('outputs/statistical_test_results.csv', index=False)
print("\nSaved: outputs/statistical_test_results.csv")

print("\n[3.3] Creating Visualizations...")

# Visualization 1: Engagement comparison box plots
fig, axes = plt.subplots(2, 2, figsize=(15, 12))

metrics_to_plot = ['total_messages', 'days_active', 'messages_per_day', 'sessions_per_week']
for idx, metric in enumerate(metrics_to_plot):
    ax = axes[idx // 2, idx % 2]
    data_to_plot = df_analysis[[metric, 'churn_status']].dropna()

    sns.boxplot(data=data_to_plot, x='churn_status', y=metric, ax=ax, palette=['#ff6b6b', '#51cf66'])
    ax.set_title(f'{metric.replace("_", " ").title()}', fontsize=12, fontweight='bold')
    ax.set_xlabel('Churn Status', fontsize=10)
    ax.set_ylabel(metric.replace("_", " ").title(), fontsize=10)

plt.tight_layout()
plt.savefig('outputs/eda_plots/engagement_comparison_boxplots.png', dpi=300, bbox_inches='tight')
print("Saved: outputs/eda_plots/engagement_comparison_boxplots.png")
plt.close()

# Visualization 2: Early behavior comparison
fig, axes = plt.subplots(1, 3, figsize=(18, 5))

early_metrics = ['early_messages', 'early_days_active', 'early_engagement_rate']
for idx, metric in enumerate(early_metrics):
    data_to_plot = df_analysis[[metric, 'churn_status']].dropna()
    sns.boxplot(data=data_to_plot, x='churn_status', y=metric, ax=axes[idx], palette=['#ff6b6b', '#51cf66'])
    axes[idx].set_title(f'{metric.replace("_", " ").title()}', fontsize=12, fontweight='bold')
    axes[idx].set_xlabel('Churn Status')
    axes[idx].set_ylabel(metric.replace("_", " ").title())

plt.tight_layout()
plt.savefig('outputs/eda_plots/early_behavior_comparison.png', dpi=300, bbox_inches='tight')
print("Saved: outputs/eda_plots/early_behavior_comparison.png")
plt.close()

# Visualization 3: Feature adoption rates
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Advanced model usage
feature_data = df_analysis.groupby(['churn_status', 'advanced_model_used']).size().unstack(fill_value=0)
feature_data = feature_data.div(feature_data.sum(axis=1), axis=0) * 100
feature_data.plot(kind='bar', stacked=False, ax=axes[0], color=['#e0e0e0', '#4CAF50'])
axes[0].set_title('Advanced Model Usage Rate by Churn Status', fontsize=12, fontweight='bold')
axes[0].set_ylabel('Percentage (%)')
axes[0].set_xlabel('Churn Status')
axes[0].legend(['Not Used', 'Used'])
axes[0].set_xticklabels(axes[0].get_xticklabels(), rotation=0)

# History feature usage
history_data = df_analysis.groupby(['churn_status', 'history_opened']).size().unstack(fill_value=0)
history_data = history_data.div(history_data.sum(axis=1), axis=0) * 100
history_data.plot(kind='bar', stacked=False, ax=axes[1], color=['#e0e0e0', '#2196F3'])
axes[1].set_title('History Feature Usage Rate by Churn Status', fontsize=12, fontweight='bold')
axes[1].set_ylabel('Percentage (%)')
axes[1].set_xlabel('Churn Status')
axes[1].legend(['Not Opened', 'Opened'])
axes[1].set_xticklabels(axes[1].get_xticklabels(), rotation=0)

plt.tight_layout()
plt.savefig('outputs/eda_plots/feature_adoption_by_churn.png', dpi=300, bbox_inches='tight')
print("Saved: outputs/eda_plots/feature_adoption_by_churn.png")
plt.close()

# Visualization 4: Onboarding analysis
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Onboarding completion rate
onb_data = df_analysis.groupby('churn_status')['onboarding_completion_rate'].agg(['mean', 'std']).reset_index()
axes[0].bar(onb_data['churn_status'], onb_data['mean'], yerr=onb_data['std'],
            capsize=5, color=['#ff6b6b', '#51cf66'], alpha=0.7)
axes[0].set_title('Onboarding Completion Rate by Churn Status', fontsize=12, fontweight='bold')
axes[0].set_ylabel('Completion Rate')
axes[0].set_xlabel('Churn Status')

# Onboarding completion binary
onb_binary = df_analysis.groupby(['churn_status', 'onboarding_completed']).size().unstack(fill_value=0)
onb_binary = onb_binary.div(onb_binary.sum(axis=1), axis=0) * 100
onb_binary.plot(kind='bar', stacked=False, ax=axes[1], color=['#ffcccc', '#90EE90'])
axes[1].set_title('Onboarding Completed (%) by Churn Status', fontsize=12, fontweight='bold')
axes[1].set_ylabel('Percentage (%)')
axes[1].set_xlabel('Churn Status')
axes[1].legend(['Not Completed', 'Completed'])
axes[1].set_xticklabels(axes[1].get_xticklabels(), rotation=0)

plt.tight_layout()
plt.savefig('outputs/eda_plots/onboarding_completion_by_churn.png', dpi=300, bbox_inches='tight')
print("Saved: outputs/eda_plots/onboarding_completion_by_churn.png")
plt.close()

# Visualization 5: Error analysis
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Error count
error_data = df_analysis[['error_count', 'churn_status']].dropna()
sns.boxplot(data=error_data, x='churn_status', y='error_count', ax=axes[0], palette=['#ff6b6b', '#51cf66'])
axes[0].set_title('Error Count by Churn Status', fontsize=12, fontweight='bold')
axes[0].set_ylabel('Error Count')
axes[0].set_xlabel('Churn Status')

# Error rate
error_rate_data = df_analysis[['error_rate', 'churn_status']].dropna()
sns.boxplot(data=error_rate_data, x='churn_status', y='error_rate', ax=axes[1], palette=['#ff6b6b', '#51cf66'])
axes[1].set_title('Error Rate by Churn Status', fontsize=12, fontweight='bold')
axes[1].set_ylabel('Error Rate')
axes[1].set_xlabel('Churn Status')

plt.tight_layout()
plt.savefig('outputs/eda_plots/error_count_by_churn.png', dpi=300, bbox_inches='tight')
print("Saved: outputs/eda_plots/error_count_by_churn.png")
plt.close()

# Visualization 6: Engagement scatter plot
plt.figure(figsize=(12, 7))
churned = df_analysis[df_analysis['churn_status'] == 'churned']
retained = df_analysis[df_analysis['churn_status'] == 'retained']

plt.scatter(churned['days_active'], churned['messages_per_day'],
            alpha=0.5, label='Churned', color='#ff6b6b', s=30)
plt.scatter(retained['days_active'], retained['messages_per_day'],
            alpha=0.5, label='Retained', color='#51cf66', s=30)

plt.xlabel('Days Active', fontsize=12)
plt.ylabel('Messages Per Day', fontsize=12)
plt.title('Engagement Pattern: Days Active vs Messages Per Day', fontsize=14, fontweight='bold')
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('outputs/eda_plots/engagement_scatter.png', dpi=300, bbox_inches='tight')
print("Saved: outputs/eda_plots/engagement_scatter.png")
plt.close()

# Visualization 7: Time to subscription
plt.figure(figsize=(12, 6))
time_to_sub = df_analysis[df_analysis['time_to_subscription_days'].notna()]
churned_sub = time_to_sub[time_to_sub['churn_status'] == 'churned']['time_to_subscription_days']
retained_sub = time_to_sub[time_to_sub['churn_status'] == 'retained']['time_to_subscription_days']

# Clip extreme outliers for better visualization
churned_sub_clip = churned_sub.clip(upper=churned_sub.quantile(0.95))
retained_sub_clip = retained_sub.clip(upper=retained_sub.quantile(0.95))

plt.hist([churned_sub_clip, retained_sub_clip], bins=30, label=['Churned', 'Retained'],
         color=['#ff6b6b', '#51cf66'], alpha=0.7, edgecolor='black')
plt.xlabel('Days to Subscription', fontsize=12)
plt.ylabel('Count', fontsize=12)
plt.title('Time to Subscription Distribution by Churn Status', fontsize=14, fontweight='bold')
plt.legend()
plt.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig('outputs/eda_plots/time_to_subscription_by_churn.png', dpi=300, bbox_inches='tight')
print("Saved: outputs/eda_plots/time_to_subscription_by_churn.png")
plt.close()

print("\n[3.4] Top Differentiators Analysis...")

# Calculate effect sizes (Cohen's d for continuous, odds ratio for binary)
differentiators = []

for metric in key_metrics:
    if metric in df_analysis.columns:
        churned_vals = df_analysis[df_analysis['churn_status'] == 'churned'][metric].dropna()
        retained_vals = df_analysis[df_analysis['churn_status'] == 'retained'][metric].dropna()

        if len(churned_vals) > 0 and len(retained_vals) > 0:
            # Cohen's d effect size
            pooled_std = np.sqrt((churned_vals.std()**2 + retained_vals.std()**2) / 2)
            if pooled_std > 0:
                cohens_d = abs((retained_vals.mean() - churned_vals.mean()) / pooled_std)
            else:
                cohens_d = 0

            # Statistical test
            _, p_value = stats.mannwhitneyu(churned_vals, retained_vals, alternative='two-sided')

            differentiators.append({
                'Feature': metric,
                'Churned_Mean': churned_vals.mean(),
                'Retained_Mean': retained_vals.mean(),
                'Difference': retained_vals.mean() - churned_vals.mean(),
                'Pct_Difference': ((retained_vals.mean() - churned_vals.mean()) / churned_vals.mean() * 100) if churned_vals.mean() != 0 else 0,
                'P_Value': p_value,
                'Effect_Size_Cohens_d': cohens_d
            })

diff_df = pd.DataFrame(differentiators)
diff_df = diff_df.sort_values('Effect_Size_Cohens_d', ascending=False)

print("\nTop 10 Differentiators (by effect size):")
print(diff_df.head(10).to_string(index=False))

diff_df.to_csv('outputs/top_differentiators.csv', index=False)
print("\nSaved: outputs/top_differentiators.csv")

# Visualization 8: Top differentiators chart
plt.figure(figsize=(12, 8))
top_10 = diff_df.head(10)
colors = ['#51cf66' if x > 0 else '#ff6b6b' for x in top_10['Difference']]

plt.barh(range(len(top_10)), top_10['Pct_Difference'], color=colors, alpha=0.7, edgecolor='black')
plt.yticks(range(len(top_10)), top_10['Feature'].str.replace('_', ' ').str.title())
plt.xlabel('% Difference (Retained vs Churned)', fontsize=12)
plt.title('Top 10 Behavioral Differentiators\n(Positive = Higher in Retained Users)',
          fontsize=14, fontweight='bold')
plt.axvline(x=0, color='black', linestyle='-', linewidth=0.8)
plt.grid(True, alpha=0.3, axis='x')
plt.tight_layout()
plt.savefig('outputs/eda_plots/top_10_churn_differentiators.png', dpi=300, bbox_inches='tight')
print("Saved: outputs/eda_plots/top_10_churn_differentiators.png")
plt.close()

print("\n" + "="*80)
print("PHASE 3 COMPLETE")
print("="*80)
print(f"\nCreated {8} visualization files in outputs/eda_plots/")
print("Created 3 analysis CSV files in outputs/")
print("\nKey Findings:")
print(f"- Total metrics compared: {len(key_metrics)}")
print(f"- Statistically significant differences (p<0.05): {len(test_df[test_df['P_Value'] < 0.05])}")
print(f"- Top differentiator: {diff_df.iloc[0]['Feature']} (Effect size: {diff_df.iloc[0]['Effect_Size_Cohens_d']:.3f})")
