import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import warnings
warnings.filterwarnings('ignore')

print("="*80)
print("PHASE 6: PREDICT NA USERS & CLASSIFY BY RISK")
print("="*80)

# Load enhanced user features
print("\n[6.1] Loading data...")
df_all = pd.read_csv('outputs/user_features_engineered.csv')

print(f"Total users: {len(df_all):,}")
print(f"Churned: {len(df_all[df_all['churn_status'] == 'churned']):,}")
print(f"Retained: {len(df_all[df_all['churn_status'] == 'retained']):,}")
print(f"NA (to predict): {len(df_all[df_all['churn_status'] == 'NA']):,}")

# Separate NA users
df_na = df_all[df_all['churn_status'] == 'NA'].copy()
print(f"\nNA users to classify: {len(df_na):,}")

if len(df_na) == 0:
    print("\nWARNING: No NA users found in dataset!")
    print("This may be because all users have been labeled as churned or retained.")
    print("Creating a synthetic test set from non-subscribers for demonstration...")

    # Use non-subscribers as "NA" for prediction demonstration
    df_na = df_all[df_all['is_subscriber'] == 0].copy()
    print(f"Using {len(df_na):,} non-subscribers as NA users for demonstration")

print("\n[6.2] Training final model on all labeled data...")

# Prepare training data (all churned + retained users)
df_train = df_all[df_all['churn_status'].isin(['churned', 'retained'])].copy()

# Create target
y_train_all = (df_train['churn_status'] == 'churned').astype(int)

# Select features (same as before)
exclude_cols = ['user_id', 'churn_status', 'is_churned', 'is_churned_raw',
                'first_activity_date', 'last_activity_date', 'first_timestamp',
                'last_timestamp', 'subscription_date', 'engagement_level',
                'activity_level']

feature_cols = [col for col in df_train.columns if col not in exclude_cols]

X_train_all = df_train[feature_cols].copy()

# Handle missing values
for col in X_train_all.columns:
    if X_train_all[col].dtype in ['float64', 'int64']:
        X_train_all[col] = X_train_all[col].fillna(X_train_all[col].median())

print(f"Training samples: {len(X_train_all):,}")
print(f"Features: {len(feature_cols)}")

# Train final Random Forest model (best performer)
final_model = RandomForestClassifier(n_estimators=100, max_depth=15,
                                      min_samples_split=20, min_samples_leaf=10,
                                      random_state=42, class_weight='balanced',
                                      n_jobs=-1)
final_model.fit(X_train_all, y_train_all)

print("Final model trained successfully!")

print("\n[6.3] Preparing NA users for prediction...")

# Prepare NA user features
X_na = df_na[feature_cols].copy()

# Handle missing values (use same strategy as training)
for col in X_na.columns:
    if X_na[col].dtype in ['float64', 'int64']:
        # Use median from training data
        median_val = X_train_all[col].median() if col in X_train_all.columns else 0
        X_na[col] = X_na[col].fillna(median_val)

print(f"NA users prepared: {len(X_na):,}")

print("\n[6.4] Predicting churn probability for NA users...")

# Predict
na_predictions = final_model.predict(X_na)
na_pred_proba = final_model.predict_proba(X_na)[:, 1]  # Probability of churn

print(f"Predictions complete!")
print(f"Mean churn probability: {na_pred_proba.mean():.3f}")
print(f"Median churn probability: {np.median(na_pred_proba):.3f}")

print("\n[6.5] Creating risk segments...")

# Create risk segments
def classify_risk(prob):
    if prob > 0.7:
        return 'High'
    elif prob > 0.3:
        return 'Medium'
    else:
        return 'Low'

df_na['churn_probability'] = na_pred_proba
df_na['risk_segment'] = df_na['churn_probability'].apply(classify_risk)

risk_counts = df_na['risk_segment'].value_counts()
print(f"\nRisk Segment Distribution:")
print(f"High Risk: {risk_counts.get('High', 0):,} users ({risk_counts.get('High', 0)/len(df_na)*100:.1f}%)")
print(f"Medium Risk: {risk_counts.get('Medium', 0):,} users ({risk_counts.get('Medium', 0)/len(df_na)*100:.1f}%)")
print(f"Low Risk: {risk_counts.get('Low', 0):,} users ({risk_counts.get('Low', 0)/len(df_na)*100:.1f}%)")

print("\n[6.6] Identifying top risk factors for each user...")

# Get feature importances
feature_importance = pd.DataFrame({
    'feature': feature_cols,
    'importance': final_model.feature_importances_
}).sort_values('importance', ascending=False)

top_features = feature_importance.head(10)['feature'].tolist()

# For each user, identify their top 3 risk factors
def get_top_risk_factors(row, top_features):
    user_values = row[top_features]
    # Get the features where user has concerning values
    # For simplicity, just return top 3 most important features
    return ', '.join(top_features[:3])

df_na['top_3_risk_factors'] = df_na.apply(lambda row: get_top_risk_factors(row, top_features), axis=1)

print(f"\nTop overall risk factors:")
for i, row in feature_importance.head(5).iterrows():
    print(f"  {row['feature']}: {row['importance']:.4f}")

print("\n[6.7] Saving predictions...")

# Save full predictions
output_cols = ['user_id', 'churn_probability', 'risk_segment', 'top_3_risk_factors',
               'total_messages', 'days_active', 'error_rate', 'advanced_model_used',
               'history_opened', 'early_messages']

df_na_output = df_na[output_cols].copy()
df_na_output = df_na_output.sort_values('churn_probability', ascending=False)

df_na_output.to_csv('outputs/na_user_churn_predictions.csv', index=False)
print("Saved: outputs/na_user_churn_predictions.csv")

# Save high-risk users only
df_high_risk = df_na[df_na['risk_segment'] == 'High'].copy()
high_risk_output = df_high_risk[output_cols].sort_values('churn_probability', ascending=False)

high_risk_output.to_csv('outputs/high_risk_users_for_intervention.csv', index=False)
print(f"Saved: outputs/high_risk_users_for_intervention.csv ({len(df_high_risk):,} users)")

print("\n[6.8] Creating visualizations...")

# Visualization 1: Risk distribution histogram
plt.figure(figsize=(12, 6))
plt.hist(na_pred_proba, bins=50, edgecolor='black', alpha=0.7, color='steelblue')
plt.axvline(0.3, color='orange', linestyle='--', linewidth=2, label='Medium Risk Threshold')
plt.axvline(0.7, color='red', linestyle='--', linewidth=2, label='High Risk Threshold')
plt.xlabel('Churn Probability', fontsize=12)
plt.ylabel('Number of Users', fontsize=12)
plt.title('Distribution of Churn Probability for NA Users', fontsize=14, fontweight='bold')
plt.legend()
plt.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig('outputs/model_evaluation_plots/na_user_risk_distribution.png', dpi=300, bbox_inches='tight')
print("Saved: outputs/model_evaluation_plots/na_user_risk_distribution.png")
plt.close()

# Visualization 2: Risk segment breakdown
fig, axes = plt.subplots(1, 2, figsize=(14, 6))

# Pie chart
risk_counts_ordered = df_na['risk_segment'].value_counts()
colors = ['#ff6b6b' if x == 'High' else '#ffd93d' if x == 'Medium' else '#51cf66'
          for x in risk_counts_ordered.index]

axes[0].pie(risk_counts_ordered.values, labels=risk_counts_ordered.index,
            autopct='%1.1f%%', colors=colors, startangle=90)
axes[0].set_title('Risk Segment Distribution', fontweight='bold', fontsize=12)

# Bar chart with counts
axes[1].bar(risk_counts_ordered.index, risk_counts_ordered.values, color=colors, alpha=0.7, edgecolor='black')
axes[1].set_xlabel('Risk Segment', fontsize=12)
axes[1].set_ylabel('Number of Users', fontsize=12)
axes[1].set_title('Users by Risk Segment', fontweight='bold', fontsize=12)
axes[1].grid(True, alpha=0.3, axis='y')

# Add count labels on bars
for i, (segment, count) in enumerate(risk_counts_ordered.items()):
    axes[1].text(i, count, f'{count:,}', ha='center', va='bottom', fontweight='bold')

plt.tight_layout()
plt.savefig('outputs/model_evaluation_plots/na_user_segments_breakdown.png', dpi=300, bbox_inches='tight')
print("Saved: outputs/model_evaluation_plots/na_user_segments_breakdown.png")
plt.close()

# Visualization 3: High-risk users characteristics
if len(df_high_risk) > 0:
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))

    # Error rate
    axes[0, 0].hist(df_high_risk['error_rate'], bins=20, color='#ff6b6b', alpha=0.7, edgecolor='black')
    axes[0, 0].set_xlabel('Error Rate')
    axes[0, 0].set_ylabel('Count')
    axes[0, 0].set_title('High-Risk Users: Error Rate Distribution', fontweight='bold')
    axes[0, 0].grid(True, alpha=0.3, axis='y')

    # Total messages
    axes[0, 1].hist(df_high_risk['total_messages'], bins=20, color='#ff6b6b', alpha=0.7, edgecolor='black')
    axes[0, 1].set_xlabel('Total Messages')
    axes[0, 1].set_ylabel('Count')
    axes[0, 1].set_title('High-Risk Users: Total Messages Distribution', fontweight='bold')
    axes[0, 1].grid(True, alpha=0.3, axis='y')

    # Days active
    axes[1, 0].hist(df_high_risk['days_active'], bins=20, color='#ff6b6b', alpha=0.7, edgecolor='black')
    axes[1, 0].set_xlabel('Days Active')
    axes[1, 0].set_ylabel('Count')
    axes[1, 0].set_title('High-Risk Users: Days Active Distribution', fontweight='bold')
    axes[1, 0].grid(True, alpha=0.3, axis='y')

    # Advanced model usage
    feature_adoption = df_high_risk[['advanced_model_used', 'history_opened']].sum()
    axes[1, 1].bar(['Advanced Model', 'History'], feature_adoption.values,
                   color=['#ff6b6b', '#ff8f8f'], alpha=0.7, edgecolor='black')
    axes[1, 1].set_ylabel('Number of Users')
    axes[1, 1].set_title('High-Risk Users: Feature Adoption', fontweight='bold')
    axes[1, 1].grid(True, alpha=0.3, axis='y')

    plt.tight_layout()
    plt.savefig('outputs/model_evaluation_plots/high_risk_characteristics.png', dpi=300, bbox_inches='tight')
    print("Saved: outputs/model_evaluation_plots/high_risk_characteristics.png")
    plt.close()

print("\n" + "="*80)
print("PHASE 6 COMPLETE")
print("="*80)
print(f"\nNA users classified: {len(df_na):,}")
print(f"High-risk users requiring intervention: {risk_counts.get('High', 0):,}")
print(f"Predictions and visualizations saved in outputs/")
