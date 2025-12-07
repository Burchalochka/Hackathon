import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

print("="*80)
print("FINAL VISUALIZATION FIXES")
print("="*80)

# Fix 1: Remove misleading early behavior chart
print("\n[1] Removing misleading 'early_behavior_comparison.png' file...")
files_to_remove = [
    'outputs/eda_plots/early_behavior_comparison.png',
    'hackathon_deliverables/5_visualizations/eda_plots/early_behavior_comparison.png'
]

for filepath in files_to_remove:
    if os.path.exists(filepath):
        os.remove(filepath)
        print(f"   Removed: {filepath}")
    else:
        print(f"   Not found: {filepath}")

# Fix 2: Recreate top differentiators chart with proper colors
print("\n[2] Fixing 'top_10_churn_differentiators.png' with correct color coding...")

df = pd.read_csv('outputs/top_differentiators.csv')
top_10 = df.head(10)

plt.figure(figsize=(12, 8))

# Color code: Green if retained > churned (positive %), Red if churned > retained (negative %)
colors = ['#51cf66' if x > 0 else '#ff6b6b' for x in top_10['Pct_Difference']]

# Create horizontal bar chart
bars = plt.barh(range(len(top_10)), top_10['Pct_Difference'], color=colors, alpha=0.7, edgecolor='black')

# Add value labels
for i, (val, effect) in enumerate(zip(top_10['Pct_Difference'], top_10['Effect_Size_Cohens_d'])):
    plt.text(val, i, f' {val:.0f}% (ES: {effect:.2f})',
             ha='left' if val > 0 else 'right', va='center', fontsize=9, fontweight='bold')

plt.yticks(range(len(top_10)), top_10['Feature'].str.replace('_', ' ').str.title())
plt.xlabel('% Difference (Retained vs Churned)', fontsize=12, fontweight='bold')
plt.title('Top 10 Churn Predictors (by Effect Size)\n' +
          'Green = Higher in Retained | Red = Higher in Churned',
          fontsize=14, fontweight='bold')
plt.axvline(x=0, color='black', linestyle='-', linewidth=1.5)
plt.grid(True, alpha=0.3, axis='x')

# Add legend
from matplotlib.patches import Patch
legend_elements = [
    Patch(facecolor='#51cf66', alpha=0.7, edgecolor='black', label='Higher in Retained (Good)'),
    Patch(facecolor='#ff6b6b', alpha=0.7, edgecolor='black', label='Higher in Churned (Bad)')
]
plt.legend(handles=legend_elements, loc='lower right', fontsize=10)

plt.tight_layout()

# Save to all locations
output_paths = [
    'outputs/eda_plots/top_10_churn_differentiators.png',
    'outputs/eda_plots_corrected/top_10_churn_differentiators.png',
    'hackathon_deliverables/5_visualizations/eda_plots/top_10_churn_differentiators.png'
]

for path in output_paths:
    plt.savefig(path, dpi=300, bbox_inches='tight')
    print(f"   Saved: {path}")

plt.close()

# Fix 3: Create a replacement for early behavior that's actually useful
print("\n[3] Creating replacement: 'session_quality_comparison.png'...")

df_features = pd.read_csv('outputs/user_features_engineered.csv')
df_analysis = df_features[df_features['churn_status'].isin(['churned', 'retained'])].copy()

fig, axes = plt.subplots(1, 3, figsize=(18, 5))

# Messages per session
sns.violinplot(data=df_analysis, x='churn_status', y='messages_per_session',
               ax=axes[0], palette=['#ff6b6b', '#51cf66'], inner='box')
axes[0].set_title('Messages Per Session\n(Engagement Depth)', fontsize=12, fontweight='bold')
axes[0].set_ylabel('Messages/Session')
axes[0].set_xlabel('Churn Status')
axes[0].set_ylim(0, 15)

# Total sessions
sns.violinplot(data=df_analysis, x='churn_status', y='total_sessions',
               ax=axes[1], palette=['#ff6b6b', '#51cf66'], inner='box')
axes[1].set_title('Total Sessions\n(Engagement Frequency)', fontsize=12, fontweight='bold')
axes[1].set_ylabel('Number of Sessions')
axes[1].set_xlabel('Churn Status')
axes[1].set_ylim(0, 15)

# Total messages
sns.violinplot(data=df_analysis, x='churn_status', y='total_messages',
               ax=axes[2], palette=['#ff6b6b', '#51cf66'], inner='box')
axes[2].set_title('Total Messages\n(Overall Volume)', fontsize=12, fontweight='bold')
axes[2].set_ylabel('Message Count')
axes[2].set_xlabel('Churn Status')
axes[2].set_ylim(0, 60)

plt.suptitle('Session Quality Comparison: Churned vs Retained\n(Snapshot period data)',
             fontsize=14, fontweight='bold', y=1.00)
plt.tight_layout()

output_paths = [
    'outputs/eda_plots/session_quality_comparison.png',
    'outputs/eda_plots_corrected/session_quality_comparison.png',
    'hackathon_deliverables/5_visualizations/eda_plots/session_quality_comparison.png'
]

for path in output_paths:
    plt.savefig(path, dpi=300, bbox_inches='tight')
    print(f"   Saved: {path}")

plt.close()

print("\n" + "="*80)
print("FINAL FIXES COMPLETE")
print("="*80)
print("\nChanges:")
print("1. ✓ Removed misleading 'early_behavior_comparison.png'")
print("2. ✓ Fixed 'top_10_churn_differentiators.png' color coding:")
print("     - Green = Higher in retained users (good)")
print("     - Red = Higher in churned users (bad)")
print("     - Now net_feedback_score shows correctly as RED (bad for churned)")
print("3. ✓ Created 'session_quality_comparison.png' as replacement")
print("     - Uses violin plots for better distribution visibility")
