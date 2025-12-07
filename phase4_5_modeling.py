import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (accuracy_score, precision_score, recall_score, f1_score,
                             roc_auc_score, confusion_matrix, classification_report,
                             roc_curve, precision_recall_curve)
import warnings
warnings.filterwarnings('ignore')

print("="*80)
print("PHASES 4 & 5: ADVANCED FEATURE ENGINEERING + PREDICTIVE MODELING")
print("="*80)

# Load user features
print("\n[4.1] Loading and preparing data...")
df = pd.read_csv('outputs/user_features.csv')

print(f"Total users: {len(df):,}")
print(f"Churned: {len(df[df['churn_status'] == 'churned']):,}")
print(f"Retained: {len(df[df['churn_status'] == 'retained']):,}")
print(f"NA: {len(df[df['churn_status'] == 'NA']):,}")

# Create advanced engineered features
print("\n[4.2] Engineering advanced features...")

# Ratio features
df['engagement_to_lifetime_ratio'] = df['days_active'] / df['lifetime_days'].clip(lower=1)
df['messages_to_sessions_ratio'] = df['total_messages'] / df['total_sessions'].clip(lower=1)
df['early_to_total_messages_ratio'] = df['early_messages'] / (df['total_messages'] + 1)
df['subscription_speed_score'] = 1 / (df['time_to_subscription_days'].fillna(999) + 1)
df['feature_exploration_score'] = (df['advanced_model_used'] + df['history_opened']) / 2
df['quality_interaction'] = (1 - df['error_rate']) * df['net_feedback_score']

# Categorical binning
df['engagement_level'] = pd.cut(df['messages_per_day'],
                                 bins=[0, df['messages_per_day'].quantile(0.33),
                                      df['messages_per_day'].quantile(0.67),
                                      df['messages_per_day'].max()],
                                 labels=['low', 'medium', 'high'], include_lowest=True)

df['activity_level'] = pd.cut(df['engagement_consistency'],
                                bins=[0, 0.33, 0.67, 1.0],
                                labels=['sporadic', 'regular', 'consistent'], include_lowest=True)

# Behavioral flags
df['onboarding_champion'] = ((df['onboarding_completed'] == 1) &
                              (df['time_to_complete_onboarding_minutes'] < df['time_to_complete_onboarding_minutes'].median())).astype(int)
df['quick_engager'] = (df['early_messages'] > df['early_messages'].quantile(0.75)).astype(int)
df['feature_explorer'] = ((df['advanced_model_used'] == 1) | (df['history_opened'] == 1)).astype(int)
df['feedback_giver'] = (df['feedback_given'] == 1).astype(int)
df['error_prone'] = (df['error_rate'] > df['error_rate'].quantile(0.75)).astype(int)
df['trial_converter'] = (df['subscribed_in_trial'] == 1).astype(int)
df['consistent_user'] = (df['engagement_consistency'] > 0.5).astype(int)

# Composite scores
def normalize(series):
    min_val, max_val = series.min(), series.max()
    if max_val - min_val > 0:
        return (series - min_val) / (max_val - min_val)
    return series

df['engagement_score'] = (0.4 * normalize(df['messages_per_day']) +
                           0.3 * normalize(df['engagement_consistency']) +
                           0.3 * normalize(df['sessions_per_week']))

df['activation_score'] = (0.5 * df['early_engagement_rate'] +
                           0.3 * df['quick_subscriber'] +
                           0.2 * df['immediate_user'])

print(f"Created {13} additional engineered features")

# Save enhanced features
df.to_csv('outputs/user_features_engineered.csv', index=False)
print("Saved: outputs/user_features_engineered.csv")

print("\n[5.1] Preparing data for modeling...")

# Filter to users with known churn status (exclude NA)
df_model = df[df['churn_status'].isin(['churned', 'retained'])].copy()

print(f"\nModeling dataset size: {len(df_model):,}")
print(f"Churned: {len(df_model[df_model['churn_status'] == 'churned']):,}")
print(f"Retained: {len(df_model[df_model['churn_status'] == 'retained']):,}")

# Create target variable
y = (df_model['churn_status'] == 'churned').astype(int)

print(f"\nChurn rate in modeling data: {y.mean()*100:.2f}%")

# Select features for modeling
exclude_cols = ['user_id', 'churn_status', 'is_churned', 'is_churned_raw',
                'first_activity_date', 'last_activity_date', 'first_timestamp',
                'last_timestamp', 'subscription_date', 'engagement_level',
                'activity_level']  # Exclude categorical and identifier columns

feature_cols = [col for col in df_model.columns if col not in exclude_cols]

X = df_model[feature_cols].copy()

# Handle missing values
print(f"\nMissing values before imputation:")
missing = X.isnull().sum()
print(missing[missing > 0])

# Fill missing values with median for numeric columns
for col in X.columns:
    if X[col].dtype in ['float64', 'int64']:
        X[col] = X[col].fillna(X[col].median())

print(f"\nFeatures for modeling: {len(feature_cols)}")
print(f"Total samples: {len(X):,}")

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3,
                                                     random_state=42, stratify=y)

print(f"\nTrain set: {len(X_train):,} samples (churn rate: {y_train.mean()*100:.2f}%)")
print(f"Test set: {len(X_test):,} samples (churn rate: {y_test.mean()*100:.2f}%)")

# Feature scaling
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

print("\n[5.2] Training Logistic Regression (Baseline Model)...")

# Train logistic regression
lr_model = LogisticRegression(random_state=42, max_iter=1000, class_weight='balanced')
lr_model.fit(X_train_scaled, y_train)

# Predictions
lr_pred = lr_model.predict(X_test_scaled)
lr_pred_proba = lr_model.predict_proba(X_test_scaled)[:, 1]

# Evaluate
lr_acc = accuracy_score(y_test, lr_pred)
lr_prec = precision_score(y_test, lr_pred)
lr_rec = recall_score(y_test, lr_pred)
lr_f1 = f1_score(y_test, lr_pred)
lr_auc = roc_auc_score(y_test, lr_pred_proba)

print(f"\nLogistic Regression Performance:")
print(f"Accuracy: {lr_acc:.4f}")
print(f"Precision: {lr_prec:.4f}")
print(f"Recall: {lr_rec:.4f}")
print(f"F1-Score: {lr_f1:.4f}")
print(f"ROC-AUC: {lr_auc:.4f}")

# Feature importance from coefficients
lr_coef_df = pd.DataFrame({
    'Feature': feature_cols,
    'Coefficient': lr_model.coef_[0]
})
lr_coef_df['Abs_Coefficient'] = lr_coef_df['Coefficient'].abs()
lr_coef_df = lr_coef_df.sort_values('Abs_Coefficient', ascending=False)

print(f"\nTop 10 Important Features (Logistic Regression):")
print(lr_coef_df.head(10)[['Feature', 'Coefficient']].to_string(index=False))

# Save classification report
with open('outputs/logistic_regression_report.txt', 'w') as f:
    f.write("LOGISTIC REGRESSION - CLASSIFICATION REPORT\n")
    f.write("="*60 + "\n\n")
    f.write(f"Accuracy: {lr_acc:.4f}\n")
    f.write(f"Precision: {lr_prec:.4f}\n")
    f.write(f"Recall: {lr_rec:.4f}\n")
    f.write(f"F1-Score: {lr_f1:.4f}\n")
    f.write(f"ROC-AUC: {lr_auc:.4f}\n\n")
    f.write("Detailed Classification Report:\n")
    f.write(classification_report(y_test, lr_pred, target_names=['Retained', 'Churned']))
    f.write("\n\nTop 20 Feature Importances (by coefficient):\n")
    f.write(lr_coef_df.head(20).to_string(index=False))

print("Saved: outputs/logistic_regression_report.txt")

print("\n[5.3] Training Random Forest (Advanced Model)...")

# Train random forest
rf_model = RandomForestClassifier(n_estimators=100, max_depth=15,
                                  min_samples_split=20, min_samples_leaf=10,
                                  random_state=42, class_weight='balanced',
                                  n_jobs=-1)
rf_model.fit(X_train, y_train)

# Predictions
rf_pred = rf_model.predict(X_test)
rf_pred_proba = rf_model.predict_proba(X_test)[:, 1]

# Evaluate
rf_acc = accuracy_score(y_test, rf_pred)
rf_prec = precision_score(y_test, rf_pred)
rf_rec = recall_score(y_test, rf_pred)
rf_f1 = f1_score(y_test, rf_pred)
rf_auc = roc_auc_score(y_test, rf_pred_proba)

print(f"\nRandom Forest Performance:")
print(f"Accuracy: {rf_acc:.4f}")
print(f"Precision: {rf_prec:.4f}")
print(f"Recall: {rf_rec:.4f}")
print(f"F1-Score: {rf_f1:.4f}")
print(f"ROC-AUC: {rf_auc:.4f}")

# Feature importance
rf_importance_df = pd.DataFrame({
    'Feature': feature_cols,
    'Importance': rf_model.feature_importances_
})
rf_importance_df = rf_importance_df.sort_values('Importance', ascending=False)

print(f"\nTop 10 Important Features (Random Forest):")
print(rf_importance_df.head(10).to_string(index=False))

# Save classification report
with open('outputs/random_forest_report.txt', 'w') as f:
    f.write("RANDOM FOREST - CLASSIFICATION REPORT\n")
    f.write("="*60 + "\n\n")
    f.write(f"Accuracy: {rf_acc:.4f}\n")
    f.write(f"Precision: {rf_prec:.4f}\n")
    f.write(f"Recall: {rf_rec:.4f}\n")
    f.write(f"F1-Score: {rf_f1:.4f}\n")
    f.write(f"ROC-AUC: {rf_auc:.4f}\n\n")
    f.write("Detailed Classification Report:\n")
    f.write(classification_report(y_test, rf_pred, target_names=['Retained', 'Churned']))
    f.write("\n\nTop 20 Feature Importances:\n")
    f.write(rf_importance_df.head(20).to_string(index=False))

print("Saved: outputs/random_forest_report.txt")

print("\n[5.4] Model Comparison...")

# Comparison table
comparison = pd.DataFrame({
    'Metric': ['Accuracy', 'Precision', 'Recall', 'F1-Score', 'ROC-AUC'],
    'Logistic_Regression': [lr_acc, lr_prec, lr_rec, lr_f1, lr_auc],
    'Random_Forest': [rf_acc, rf_prec, rf_rec, rf_f1, rf_auc]
})

comparison['Winner'] = comparison.apply(lambda row: 'Random Forest' if row['Random_Forest'] > row['Logistic_Regression']
                                        else ('Logistic Regression' if row['Logistic_Regression'] > row['Random_Forest']
                                             else 'Tie'), axis=1)

print("\nModel Comparison:")
print(comparison.to_string(index=False))

comparison.to_csv('outputs/model_performance_comparison.csv', index=False)
print("\nSaved: outputs/model_performance_comparison.csv")

# Determine best model
best_model = rf_model if rf_auc > lr_auc else lr_model
best_model_name = 'Random Forest' if rf_auc > lr_auc else 'Logistic Regression'
print(f"\nBest Model (by ROC-AUC): {best_model_name}")

print("\n[5.5] Creating Model Evaluation Visualizations...")

# Create model evaluation plots directory
import os
os.makedirs('outputs/model_evaluation_plots', exist_ok=True)

# Confusion Matrices
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Logistic Regression
cm_lr = confusion_matrix(y_test, lr_pred)
sns.heatmap(cm_lr, annot=True, fmt='d', cmap='Blues', ax=axes[0],
            xticklabels=['Retained', 'Churned'], yticklabels=['Retained', 'Churned'])
axes[0].set_title(f'Logistic Regression\nAccuracy: {lr_acc:.3f}', fontweight='bold')
axes[0].set_ylabel('True Label')
axes[0].set_xlabel('Predicted Label')

# Random Forest
cm_rf = confusion_matrix(y_test, rf_pred)
sns.heatmap(cm_rf, annot=True, fmt='d', cmap='Greens', ax=axes[1],
            xticklabels=['Retained', 'Churned'], yticklabels=['Retained', 'Churned'])
axes[1].set_title(f'Random Forest\nAccuracy: {rf_acc:.3f}', fontweight='bold')
axes[1].set_ylabel('True Label')
axes[1].set_xlabel('Predicted Label')

plt.tight_layout()
plt.savefig('outputs/model_evaluation_plots/confusion_matrices.png', dpi=300, bbox_inches='tight')
print("Saved: outputs/model_evaluation_plots/confusion_matrices.png")
plt.close()

# ROC Curves Comparison
plt.figure(figsize=(10, 7))

# Logistic Regression ROC
fpr_lr, tpr_lr, _ = roc_curve(y_test, lr_pred_proba)
plt.plot(fpr_lr, tpr_lr, label=f'Logistic Regression (AUC = {lr_auc:.3f})', linewidth=2)

# Random Forest ROC
fpr_rf, tpr_rf, _ = roc_curve(y_test, rf_pred_proba)
plt.plot(fpr_rf, tpr_rf, label=f'Random Forest (AUC = {rf_auc:.3f})', linewidth=2)

# Diagonal line
plt.plot([0, 1], [0, 1], 'k--', label='Random Classifier', linewidth=1)

plt.xlabel('False Positive Rate', fontsize=12)
plt.ylabel('True Positive Rate', fontsize=12)
plt.title('ROC Curves - Model Comparison', fontsize=14, fontweight='bold')
plt.legend(loc='lower right')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('outputs/model_evaluation_plots/model_comparison_roc.png', dpi=300, bbox_inches='tight')
print("Saved: outputs/model_evaluation_plots/model_comparison_roc.png")
plt.close()

# Feature Importance Comparison
fig, axes = plt.subplots(1, 2, figsize=(16, 8))

# Logistic Regression top features
top_lr = lr_coef_df.head(15)
axes[0].barh(range(len(top_lr)), top_lr['Coefficient'], color='steelblue', alpha=0.7)
axes[0].set_yticks(range(len(top_lr)))
axes[0].set_yticklabels(top_lr['Feature'].str.replace('_', ' ').str.title())
axes[0].set_xlabel('Coefficient')
axes[0].set_title('Logistic Regression - Top 15 Features', fontweight='bold')
axes[0].axvline(x=0, color='black', linestyle='-', linewidth=0.8)
axes[0].invert_yaxis()

# Random Forest top features
top_rf = rf_importance_df.head(15)
axes[1].barh(range(len(top_rf)), top_rf['Importance'], color='forestgreen', alpha=0.7)
axes[1].set_yticks(range(len(top_rf)))
axes[1].set_yticklabels(top_rf['Feature'].str.replace('_', ' ').str.title())
axes[1].set_xlabel('Importance')
axes[1].set_title('Random Forest - Top 15 Features', fontweight='bold')
axes[1].invert_yaxis()

plt.tight_layout()
plt.savefig('outputs/model_evaluation_plots/feature_importance_comparison.png', dpi=300, bbox_inches='tight')
print("Saved: outputs/model_evaluation_plots/feature_importance_comparison.png")
plt.close()

print("\n" + "="*80)
print("PHASES 4 & 5 COMPLETE")
print("="*80)
print(f"\nBest performing model: {best_model_name}")
print(f"Best model ROC-AUC: {max(lr_auc, rf_auc):.4f}")
print(f"\nModel files and visualizations saved in outputs/")
