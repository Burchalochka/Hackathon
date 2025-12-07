# Churn Analysis Hackathon Guide for Claude Code

## Quick Overview for Human

### What We're Analyzing
Mobile AI assistant app where users complete onboarding quiz, subscribe (weekly trial or annual), and use chat features. Goal: Predict which users will cancel their subscription (churn) and why.

### Key Metrics Summary

**Engagement:**
- Messages sent, Days active, Sessions, Message frequency
- Early engagement (first 7 days behavior)

**Feature Adoption:**
- Advanced model usage, History menu usage, Onboarding completion

**Conversion:**
- Time to subscription, Paywall → subscription rate, Subscription type

**Churn Indicators:**
- Days to churn, Error rate, Engagement decline, Recency

### Analysis Workflow
1. Load & explore data → 2. Create user profiles → 3. Compare churned vs retained → 4. Engineer features → 5. Build predictive models → 6. Generate insights → 7. Create presentation materials

---

## PHASE 1: Data Loading & Initial Exploration

### Objective
Understand the dataset structure, event types, and data quality.

### Tasks

#### Task 1.1: Load and Inspect Data
```python
# Load the main dataset
# Expected columns: user_id, event_type, timestamp, event_properties, etc.
# Show:
# - First 10 rows
# - Dataset shape
# - Column names and data types
# - Basic info about the dataset
```

#### Task 1.2: Understand Event Types
```python
# Display:
# - All unique event types and their counts
# - Sample rows for each major event type
# - Event type distribution (bar chart)
#
# Expected event types might include:
# - onboarding_start, onboarding_step, onboarding_complete
# - paywall_view, paywall_close
# - subscription_start, subscription_cancel
# - chat_message_sent, chat_response_received
# - model_switched, history_opened
# - error_occurred
```

#### Task 1.3: Data Quality Check
```python
# Check for:
# - Missing values per column (show counts and percentages)
# - Duplicate rows
# - Date range (min and max timestamp)
# - Number of unique users
# - Events per user distribution (histogram)
# - Any obvious data quality issues
```

#### Task 1.4: Understand User Segments
```python
# If there's a churn_status or similar column:
# - Count users by churn status (churned, retained, NA, etc.)
# - Show percentage breakdown
# - Create pie chart of user segments
#
# If there's subscription information:
# - Count by subscription type
# - Show conversion funnel metrics if possible
```

### Expected Outputs
- `data_summary.txt` with key statistics
- `event_distribution.png` - bar chart of event types
- `user_segments.png` - pie chart of churn status
- Understanding of data structure for next phases

---

## PHASE 2: User-Level Feature Engineering

### Objective
Transform event-level data into user-level features for analysis and modeling.

### Tasks

#### Task 2.1: Engagement Metrics
```python
# For each user, calculate:
#
# BASIC ENGAGEMENT:
# - total_messages: Count of chat messages sent
# - total_responses: Count of responses received
# - days_active: Number of unique days with any activity
# - total_sessions: Count of distinct sessions (session = events within 30min window)
# - avg_messages_per_session: total_messages / total_sessions
# - lifetime_days: Days from first event to last event
#
# TEMPORAL:
# - first_activity_date: Date of first event
# - last_activity_date: Date of last event
# - install_date: Date of first event (assuming install)
#
# FREQUENCY:
# - messages_per_day: total_messages / days_active (intensity)
# - sessions_per_week: (total_sessions / lifetime_days) * 7
# - engagement_consistency: days_active / lifetime_days (regularity)
```

#### Task 2.2: Onboarding Metrics
```python
# For each user, calculate:
#
# - onboarding_started: Binary (1 if onboarding_start event exists)
# - onboarding_completed: Binary (1 if onboarding_complete event exists)
# - onboarding_steps_completed: Count of onboarding_step events
# - onboarding_completion_rate: steps_completed / total_possible_steps
# - time_to_complete_onboarding_minutes: Time from start to complete (in minutes)
# - onboarding_skip_count: Count of skip events during onboarding
#
# Handle cases where onboarding wasn't completed (use NaN or 0 appropriately)
```

#### Task 2.3: Conversion & Subscription Metrics
```python
# For each user, calculate:
#
# PAYWALL:
# - paywall_views: Count of paywall_view events
# - paywall_view_duration_avg: Average time spent viewing paywall (if tracked)
#
# SUBSCRIPTION:
# - is_subscriber: Binary (1 if subscription_start event exists)
# - subscription_type: 'weekly_trial', 'annual', or 'none'
# - subscription_date: Date of subscription_start event
# - time_to_subscription_days: Days from install to subscription
# - subscribed_in_trial: Binary (1 if subscribed within trial period)
#
# CONVERSION RATES:
# - paywall_to_subscription: Binary (1 if subscribed after viewing paywall)
```

#### Task 2.4: Feature Usage Metrics
```python
# For each user, calculate:
#
# ADVANCED FEATURES:
# - advanced_model_used: Binary (1 if model_switched event exists)
# - advanced_model_count: Count of times switched to advanced model
# - history_opened: Binary (1 if history_opened event exists)
# - history_open_count: Count of history_opened events
#
# FEEDBACK:
# - total_likes: Count of like/positive_feedback events
# - total_dislikes: Count of dislike/negative_feedback events
# - feedback_given: Binary (1 if any feedback provided)
# - net_feedback_score: total_likes - total_dislikes
#
# ERRORS:
# - error_count: Count of error_occurred events
# - error_rate: error_count / total_messages (if messages > 0)
# - had_errors: Binary (1 if error_count > 0)
```

#### Task 2.5: Churn Metrics
```python
# For each user, calculate:
#
# - churn_status: 'churned', 'retained', 'NA', or as provided in data
# - is_churned: Binary (1 if churned, 0 if retained, NaN if NA)
# - churn_date: Date of subscription_cancel event (if churned)
# - days_to_churn: Days from subscription to cancellation (if churned)
# - days_active_before_churn: Days with activity before churn
#
# RECENCY (for all users):
# - days_since_last_activity: Days from last_activity_date to data cutoff date
# - inactive_last_7days: Binary (1 if no activity in last 7 days but was active before)
# - inactive_last_14days: Binary (1 if no activity in last 14 days)
```

#### Task 2.6: Early Behavior Metrics (First 7 Days)
```python
# These are strong predictors - behavior in first week:
#
# - early_messages: Count of messages in first 7 days
# - early_sessions: Count of sessions in first 7 days
# - early_days_active: Number of days active in first 7 days
# - early_engagement_rate: early_days_active / 7
# - quick_subscriber: Binary (1 if subscribed within 3 days)
# - immediate_user: Binary (1 if first message within 1 hour of install)
```

#### Task 2.7: Create User Features DataFrame
```python
# Combine all metrics into single DataFrame:
# - One row per user_id
# - All calculated features as columns
# - Handle missing values appropriately
# - Show summary statistics for all features
# - Save to 'user_features.csv'
#
# Display:
# - Shape of user_features
# - First 10 rows
# - Summary statistics (describe())
# - Missing value report
```

### Expected Outputs
- `user_features.csv` - Main dataset for analysis (one row per user)
- `feature_summary_statistics.csv` - Descriptive stats for all features
- Console output showing data quality and feature distributions

---

## PHASE 3: Exploratory Data Analysis (EDA)

### Objective
Compare churned vs retained users to identify behavioral differences and generate insights.

### Tasks

#### Task 3.1: Segment Summary Statistics
```python
# Filter user_features to only churned and retained users (exclude NA)
# Create comparison table showing mean, median, std for key metrics by segment:
#
# Metrics to compare:
# - total_messages, days_active, sessions_per_week, messages_per_day
# - onboarding_completion_rate, time_to_subscription_days
# - advanced_model_used, history_opened, error_rate
# - early_messages, early_days_active
# - days_to_churn (for churned only)
#
# Show as formatted table with columns: [Metric, Churned_Mean, Retained_Mean, Difference, Pct_Difference]
# Sort by absolute percentage difference (descending)
```

#### Task 3.2: Statistical Tests
```python
# For continuous metrics, perform t-tests or Mann-Whitney U tests:
# Test if churned vs retained groups have significantly different distributions
#
# Key metrics to test:
# - total_messages
# - days_active
# - messages_per_day
# - error_rate
# - time_to_subscription_days
# - early_messages
#
# Create results table: [Metric, Test_Used, Statistic, P_Value, Significant_at_0.05]
# Highlight statistically significant differences
```

#### Task 3.3: Engagement Analysis Visualizations
```python
# Create comparison visualizations (churned vs retained):
#
# 1. Box plots side-by-side:
#    - total_messages
#    - days_active
#    - messages_per_day
#    - sessions_per_week
#    Save as 'engagement_comparison_boxplots.png'
#
# 2. Histogram overlays (churned=red, retained=blue, transparency):
#    - total_messages (log scale if needed)
#    - days_active
#    Save as 'engagement_distribution_histograms.png'
#
# 3. Scatter plot:
#    - X: days_active, Y: messages_per_day, color by churn_status
#    - Add trend lines for each group
#    Save as 'engagement_scatter.png'
```

#### Task 3.4: Onboarding Analysis
```python
# Analyze onboarding impact on churn:
#
# 1. Completion rate bar chart:
#    - X: churn_status, Y: onboarding_completion_rate (average)
#    - Add error bars (std or confidence intervals)
#    Save as 'onboarding_completion_by_churn.png'
#
# 2. Chi-square test:
#    - Test independence of onboarding_completed (binary) and churn_status
#    - Report: chi2 statistic, p-value, interpretation
#
# 3. Time to complete analysis:
#    - Compare time_to_complete_onboarding_minutes between segments
#    - Box plot visualization
#    Save as 'onboarding_time_by_churn.png'
```

#### Task 3.5: Feature Adoption Analysis
```python
# Analyze advanced feature usage:
#
# 1. Stacked bar charts showing adoption rates:
#    - Chart 1: advanced_model_used by churn_status
#    - Chart 2: history_opened by churn_status
#    Save as 'feature_adoption_by_churn.png'
#
# 2. Calculate adoption rate differences:
#    - % of churned users using advanced model
#    - % of retained users using advanced model
#    - Difference and relative risk
#    Create summary table
#
# 3. Chi-square tests for feature adoption vs churn
```

#### Task 3.6: Conversion Pattern Analysis
```python
# Analyze subscription behavior:
#
# 1. Time to subscription distribution:
#    - Histogram of time_to_subscription_days by churn_status
#    - Compare medians
#    Save as 'time_to_subscription_by_churn.png'
#
# 2. Subscription type analysis:
#    - Stacked bar: subscription_type distribution by churn_status
#    - Calculate churn rate by subscription type
#    Save as 'subscription_type_churn_rates.png'
#
# 3. Quick subscriber analysis:
#    - Compare churn rate for quick_subscriber (yes/no)
#    - Bar chart visualization
```

#### Task 3.7: Error & Quality Analysis
```python
# Analyze error impact on churn:
#
# 1. Error count distribution:
#    - Box plot: error_count by churn_status
#    Save as 'error_count_by_churn.png'
#
# 2. Error rate analysis:
#    - Compare error_rate between segments
#    - Scatter: error_rate vs days_to_churn (for churned users)
#    Save as 'error_rate_analysis.png'
#
# 3. Feedback analysis:
#    - Compare net_feedback_score between segments
#    - Satisfaction correlation with retention
```

#### Task 3.8: Early Behavior Analysis
```python
# Analyze first 7 days behavior (strong predictor):
#
# 1. Early engagement comparison:
#    - Side-by-side box plots for:
#      * early_messages
#      * early_days_active
#      * early_engagement_rate
#    Save as 'early_behavior_comparison.png'
#
# 2. Early engagement thresholds:
#    - Calculate churn rate by early_messages quartiles
#    - Find "safe zone" threshold (where churn drops significantly)
#    - Visualize as line chart
#    Save as 'early_engagement_threshold_analysis.png'
```

#### Task 3.9: Temporal & Recency Analysis
```python
# Analyze activity patterns over time:
#
# 1. Recency analysis:
#    - Compare days_since_last_activity between segments
#    - For churned users: analyze activity in last week before churn
#
# 2. Lifecycle analysis:
#    - For churned users: plot activity distribution from subscription to churn
#    - For retained users: plot current activity levels
#    Save as 'user_lifecycle_activity.png'
#
# 3. Engagement decline detection:
#    - Identify if churned users show engagement decline before canceling
```

#### Task 3.10: Top Differentiators Summary
```python
# Create master summary of top differences:
#
# Calculate for each feature:
# - Churned user mean/rate
# - Retained user mean/rate
# - Absolute difference
# - Percentage difference
# - Statistical significance (p-value)
# - Effect size (Cohen's d for continuous, odds ratio for binary)
#
# Rank by effect size or percentage difference
# Display top 15 differentiating features
# Save as 'top_differentiators.csv'
#
# Create visualization: horizontal bar chart of top 10 differences
# Save as 'top_10_churn_differentiators.png'
```

### Expected Outputs
- Multiple PNG visualizations in 'eda_plots/' folder
- `segment_comparison_statistics.csv` - Statistical summaries
- `statistical_test_results.csv` - Significance tests
- `top_differentiators.csv` - Ranked feature differences
- Key insights document summarizing findings

---

## PHASE 4: Advanced Feature Engineering for Modeling

### Objective
Create additional engineered features to improve predictive model performance.

### Tasks

#### Task 4.1: Ratio & Derived Features
```python
# Create interaction and ratio features:
#
# - engagement_to_lifetime_ratio: days_active / lifetime_days
# - messages_to_sessions_ratio: total_messages / total_sessions
# - early_to_total_messages_ratio: early_messages / total_messages
# - subscription_speed_score: 1 / (time_to_subscription_days + 1) [faster = higher]
# - feature_exploration_score: (advanced_model_used + history_opened) / 2
# - quality_interaction: (1 - error_rate) * net_feedback_score
```

#### Task 4.2: Categorical Binning
```python
# Create categorical bins for continuous features:
#
# - engagement_level: ['low', 'medium', 'high'] based on messages_per_day quartiles
# - activity_level: ['sporadic', 'regular', 'consistent'] based on engagement_consistency
# - early_adopter_type: ['immediate', 'fast', 'slow', 'none'] based on time_to_subscription
# - power_user: Binary (1 if messages_per_day > 75th percentile)
# - at_risk: Binary (1 if inactive_last_7days AND was previously active)
```

#### Task 4.3: Behavioral Flags
```python
# Create binary flags for specific behaviors:
#
# - onboarding_champion: onboarding_completed AND time_to_complete < median
# - quick_engager: early_messages > 75th percentile
# - feature_explorer: advanced_model_used OR history_opened
# - feedback_giver: feedback_given == 1
# - error_prone: error_rate > 75th percentile
# - trial_converter: subscribed_in_trial == 1
# - consistent_user: engagement_consistency > 0.5
```

#### Task 4.4: Aggregate Scores
```python
# Create composite scores:
#
# - engagement_score: Weighted combination of:
#   * messages_per_day (normalized)
#   * engagement_consistency (normalized)
#   * sessions_per_week (normalized)
#   Weight: 0.4, 0.3, 0.3
#
# - onboarding_quality_score: Weighted combination of:
#   * onboarding_completed (binary)
#   * onboarding_completion_rate (normalized)
#   * (1 - time_to_complete_onboarding normalized)
#   Weight: 0.5, 0.3, 0.2
#
# - activation_score: Weighted combination of:
#   * early_engagement_rate
#   * quick_subscriber
#   * immediate_user
#   Weight: 0.5, 0.3, 0.2
#
# All scores should be scaled 0-1
```

#### Task 4.5: Update User Features
```python
# Add all new features to user_features DataFrame
# Show correlation matrix for new features vs is_churned
# Identify highly correlated features (multicollinearity check)
# Save updated DataFrame to 'user_features_engineered.csv'
```

### Expected Outputs
- `user_features_engineered.csv` - Enhanced dataset with all features
- `feature_correlation_matrix.png` - Heatmap of feature correlations
- `multicollinearity_report.txt` - VIF scores for features

---

## PHASE 5: Predictive Modeling

### Objective
Build and evaluate classification models to predict user churn.

### Tasks

#### Task 5.1: Data Preparation for Modeling
```python
# Prepare data for machine learning:
#
# 1. Filter dataset:
#    - Include only users with churn_status in ['churned', 'retained']
#    - Exclude users with churn_status == 'NA' (we'll predict these later)
#
# 2. Create target variable:
#    - y = 1 if churn_status == 'churned'
#    - y = 0 if churn_status == 'retained'
#
# 3. Select features for modeling:
#    - Exclude: user_id, dates, churn_status, is_churned, churn_date
#    - Include: All numeric features and engineered features
#    - Encode categorical features if any (one-hot encoding)
#
# 4. Handle missing values:
#    - Check for NaN values
#    - Impute with median for numeric features OR
#    - Drop rows with missing values if < 5% of data
#
# 5. Train-test split:
#    - 70% training, 30% testing
#    - Use stratified split (maintain churn rate in both sets)
#    - Set random_state=42 for reproducibility
#
# 6. Feature scaling:
#    - Standardize features (mean=0, std=1) using StandardScaler
#    - Fit on training set, transform both train and test
#
# Display:
# - Training set size and churn rate
# - Test set size and churn rate
# - Number of features used
# - List of features included
```

#### Task 5.2: Baseline Model - Logistic Regression
```python
# Train interpretable baseline model:
#
# 1. Train Logistic Regression:
#    - Use default parameters initially
#    - Fit on training data
#
# 2. Make predictions:
#    - Predict on test set (both classes and probabilities)
#
# 3. Evaluate performance:
#    - Accuracy
#    - Precision (what % of predicted churns are actually churns)
#    - Recall (what % of actual churns did we catch)
#    - F1-score (harmonic mean of precision and recall)
#    - ROC-AUC score
#
# 4. Visualizations:
#    - Confusion matrix (heatmap)
#    - ROC curve with AUC score
#    - Precision-Recall curve
#    Save as 'logistic_regression_evaluation.png'
#
# 5. Feature importance:
#    - Extract coefficients
#    - Show top 10 positive coefficients (increase churn risk)
#    - Show top 10 negative coefficients (decrease churn risk)
#    - Create horizontal bar chart of top 20 coefficients
#    Save as 'logistic_regression_feature_importance.png'
#
# 6. Create classification report:
#    - Detailed metrics for both classes
#    - Save as 'logistic_regression_report.txt'
```

#### Task 5.3: Advanced Model - Random Forest
```python
# Train ensemble model for better performance:
#
# 1. Train Random Forest Classifier:
#    - n_estimators=100
#    - max_depth=10
#    - min_samples_split=20
#    - min_samples_leaf=10
#    - random_state=42
#    - class_weight='balanced' (handle class imbalance)
#
# 2. Make predictions:
#    - Predict on test set
#
# 3. Evaluate performance:
#    - Same metrics as logistic regression
#    - Compare with baseline
#
# 4. Visualizations:
#    - Confusion matrix
#    - ROC curve
#    - Precision-Recall curve
#    Save as 'random_forest_evaluation.png'
#
# 5. Feature importance:
#    - Extract feature_importances_
#    - Rank features by importance
#    - Create horizontal bar chart of top 20 features
#    Save as 'random_forest_feature_importance.png'
#
# 6. Create classification report:
#    Save as 'random_forest_report.txt'
```

#### Task 5.4: Model Comparison
```python
# Compare both models side-by-side:
#
# 1. Create comparison table:
#    Columns: [Metric, Logistic_Regression, Random_Forest, Winner]
#    Rows: Accuracy, Precision, Recall, F1, ROC-AUC
#
# 2. Side-by-side ROC curves:
#    - Plot both models on same chart
#    - Show AUC for each
#    Save as 'model_comparison_roc.png'
#
# 3. Feature importance comparison:
#    - Show top 15 features from both models
#    - Highlight features that are important in both
#    - Create side-by-side bar charts
#    Save as 'feature_importance_comparison.png'
#
# 4. Recommendation:
#    - Which model to use for production?
#    - Why? (balance of performance and interpretability)
```

#### Task 5.5: Hyperparameter Tuning (Optional if time permits)
```python
# Fine-tune the best performing model:
#
# If Random Forest is better:
# - Use GridSearchCV or RandomizedSearchCV
# - Parameters to tune:
#   * n_estimators: [50, 100, 200]
#   * max_depth: [5, 10, 15, 20]
#   * min_samples_split: [10, 20, 50]
#   * min_samples_leaf: [5, 10, 20]
#
# - Use 5-fold cross-validation
# - Scoring: 'roc_auc' or 'f1'
# - Show best parameters found
# - Evaluate tuned model on test set
# - Compare with untuned model
```

#### Task 5.6: Predict NA Users (Churn Risk Scoring)
```python
# Apply best model to users with churn_status == 'NA':
#
# 1. Filter NA users from original dataset
# 2. Prepare features (same preprocessing as training)
# 3. Predict churn probability for each NA user
# 4. Create risk segments:
#    - High risk: probability > 0.7
#    - Medium risk: 0.3 < probability <= 0.7
#    - Low risk: probability <= 0.3
#
# 5. Create output DataFrame:
#    Columns: [user_id, churn_probability, risk_segment, top_3_risk_factors]
#    - For top_3_risk_factors: identify which features contribute most to their risk
#
# 6. Analyze NA user predictions:
#    - Distribution of churn probabilities (histogram)
#    - Count by risk segment (bar chart)
#    Save as 'na_user_risk_distribution.png'
#
# 7. Save predictions:
#    Save as 'na_user_churn_predictions.csv'
#
# 8. Highlight high-risk users:
#    - Create separate file with only high-risk users
#    - Include their key metrics for intervention planning
#    Save as 'high_risk_users_for_intervention.csv'
```

### Expected Outputs
- `logistic_regression_evaluation.png` - Model performance visualizations
- `random_forest_evaluation.png` - Model performance visualizations
- `model_comparison_roc.png` - Side-by-side comparison
- `feature_importance_comparison.png` - Feature importance from both models
- `model_performance_comparison.csv` - Metrics table
- `na_user_churn_predictions.csv` - Predictions for NA users
- `high_risk_users_for_intervention.csv` - High-risk user list
- Text files with detailed classification reports

---

## PHASE 6: Business Insights & Recommendations

### Objective
Translate findings into actionable business recommendations.

### Tasks

#### Task 6.1: Key Findings Summary
```python
# Create structured summary of discoveries:
#
# 1. TOP 5 BEHAVIORAL DIFFERENCES:
#    - List the 5 strongest differentiators between churned and retained
#    - For each: metric name, difference magnitude, significance
#    - One-sentence interpretation of business meaning
#
# 2. CRITICAL MOMENTS IN USER JOURNEY:
#    - Identify key decision points (e.g., onboarding, first week, first error)
#    - Show how churned users behave differently at these moments
#
# 3. CHURN RISK FACTORS (from model):
#    - Top 5 features that predict churn
#    - Practical meaning of each factor
#    - Threshold values that indicate high risk
#
# 4. PROTECTIVE FACTORS:
#    - What behaviors are associated with retention?
#    - Success patterns we should encourage
#
# Save as 'key_findings_summary.txt' with clear structure
```

#### Task 6.2: Actionable Recommendations
```python
# Generate specific, actionable recommendations:
#
# For each finding, create recommendation with:
# - Problem statement
# - Specific action to take
# - Expected impact (qualitative)
# - Implementation difficulty (Low/Medium/High)
# - Priority (High/Medium/Low)
#
# CATEGORIES:
#
# 1. ONBOARDING OPTIMIZATION:
#    - If onboarding completion is low: simplify or shorten
#    - If time to complete is long: remove friction
#    - If completion predicts retention: incentivize completion
#
# 2. EARLY ENGAGEMENT:
#    - If early_messages predicts retention: nudges in first 7 days
#    - If quick_subscriber has lower churn: encourage fast conversion
#    - Set engagement milestones for first week
#
# 3. FEATURE ADOPTION:
#    - If advanced features predict retention: in-app tutorials
#    - If history usage reduces churn: highlight this feature
#    - Gamification or rewards for feature exploration
#
# 4. ERROR REDUCTION:
#    - If error_rate predicts churn: improve error handling
#    - Quality improvements for high-error scenarios
#    - Better error messages and recovery paths
#
# 5. RE-ENGAGEMENT:
#    - For users showing engagement decline: automated nudges
#    - For inactive users: win-back campaigns
#    - Personalized content based on usage patterns
#
# 6. SUBSCRIPTION STRATEGY:
#    - If trial users churn more: optimize trial experience
#    - If time to subscription matters: reduce paywall friction
#    - Pricing or offering adjustments
#
# 7. PREDICTIVE INTERVENTION:
#    - Use churn model to identify at-risk users proactively
#    - Automated interventions for high-risk segments
#    - Personalized retention campaigns
#
# Save as 'recommendations.csv' with columns:
# [Category, Problem, Recommendation, Expected_Impact, Difficulty, Priority]
```

#### Task 6.3: Estimated Impact Calculations
```python
# Quantify potential impact of recommendations:
#
# For top 3 recommendations:
#
# 1. Calculate baseline metrics:
#    - Current churn rate
#    - Number of users at risk
#    - Revenue impact of churn
#
# 2. Estimate improvement:
#    - Conservative scenario (e.g., 10% reduction in churn)
#    - Moderate scenario (e.g., 20% reduction)
#    - Optimistic scenario (e.g., 35% reduction)
#
# 3. Calculate business impact:
#    - Users saved from churning
#    - Revenue retained (if revenue data available)
#    - Lifetime value impact
#
# Create impact table showing scenarios
# Save as 'impact_estimation.csv'
```

#### Task 6.4: User Segmentation Strategy
```python
# Propose user segments for targeted interventions:
#
# Based on model and analysis, define segments:
#
# 1. CHAMPIONS (Low risk, high engagement):
#    - Characteristics: high messages_per_day, low error_rate, feature explorers
#    - Action: Upsell, referral programs, testimonials
#
# 2. AT-RISK POWER USERS (High engagement but showing decline):
#    - Characteristics: historically high engagement, recent decline
#    - Action: Proactive outreach, feedback collection, VIP support
#
# 3. STRUGGLING USERS (Low engagement, high errors):
#    - Characteristics: low messages_per_day, high error_rate
#    - Action: Tutorial content, simplified UX, customer success check-in
#
# 4. TRIAL OPTIMIZERS (In trial, on the fence):
#    - Characteristics: moderate engagement, trial period ending soon
#    - Action: Highlight value, success stories, limited-time offers
#
# 5. DORMANT USERS (Inactive but not churned):
#    - Characteristics: no activity in 14+ days
#    - Action: Win-back campaigns, "new features" announcements
#
# For each segment:
# - Size (count and %)
# - Key characteristics
# - Current churn rate
# - Recommended actions
#
# Save as 'user_segmentation_strategy.csv'
# Create visualization showing segment sizes and churn rates
# Save as 'user_segments_overview.png'
```

### Expected Outputs
- `key_findings_summary.txt` - Structured findings
- `recommendations.csv` - Detailed action items
- `impact_estimation.csv` - Quantified business impact
- `user_segmentation_strategy.csv` - Segment definitions and actions
- `user_segments_overview.png` - Segment visualization

---

## PHASE 7: Presentation Materials Creation

### Objective
Create compelling presentation materials for the final pitch.

### Tasks

#### Task 7.1: Executive Summary Document
```python
# Create 1-page executive summary:
#
# Include:
# - Problem statement (2 sentences)
# - Approach overview (3 bullet points)
# - Key findings (top 3, 1 sentence each)
# - Top 3 recommendations (1 sentence each)
# - Expected impact (1-2 sentences with numbers)
#
# Format as clean, readable text document
# Save as 'executive_summary.txt'
```

#### Task 7.2: Key Visualizations for Presentation
```python
# Create polished versions of most important charts:
#
# 1. "The Churn Problem" - Single slide visual:
#    - Current churn rate (big number)
#    - User funnel showing dropoff
#    - Users at risk (from NA predictions)
#    Save as 'presentation_01_problem.png'
#
# 2. "Behavioral Differences" - Single slide:
#    - Top 5 differences between churned and retained
#    - Clean bar chart or dot plot
#    - Clear labels and percentages
#    Save as 'presentation_02_differences.png'
#
# 3. "Critical Moments" - User journey:
#    - Timeline showing key events (install, onboarding, first message, subscription)
#    - Annotate where churned users differ
#    - Show engagement levels over time for both groups
#    Save as 'presentation_03_journey.png'
#
# 4. "Predictive Model Performance" - Single slide:
#    - ROC curve of best model
#    - Key metrics in callout boxes (Accuracy, Precision, Recall, AUC)
#    - "X% of churns can be predicted with Y% accuracy"
#    Save as 'presentation_04_model.png'
#
# 5. "Feature Importance" - Single slide:
#    - Top 10 churn predictors
#    - Clean horizontal bar chart
#    - Icons or colors for categories (engagement, onboarding, features)
#    Save as 'presentation_05_importance.png'
#
# 6. "At-Risk Users" - Single slide:
#    - Risk distribution of NA users
#    - Number of high/medium/low risk users
#    - "X users need immediate attention"
#    Save as 'presentation_06_at_risk.png'
#
# 7. "Recommendations" - Single slide:
#    - Top 3 recommendations with icons
#    - Expected impact for each
#    - Implementation timeline suggestion
#    Save as 'presentation_07_recommendations.png'
#
# 8. "Expected Impact" - Single slide:
#    - Show scenarios (conservative, moderate, optimistic)
#    - Users saved, revenue impact
#    - ROI projection
#    Save as 'presentation_08_impact.png'
#
# Use consistent color scheme, large fonts, minimal text
```

#### Task 7.3: Talking Points Document
```python
# Create speaking notes for presentation:
#
# For each slide, provide:
# - Main message (1 sentence)
# - 3-4 talking points
# - Anticipated questions and answers
# - Transitions to next slide
#
# Include:
# - Opening hook (compelling stat or story)
# - Closing call-to-action
# - Time allocation per slide (for 5-7 minute presentation)
#
# Save as 'presentation_talking_points.txt'
```

#### Task 7.4: Data Appendix
```python
# Create supplementary materials for Q&A:
#
# Compile into single document:
# - Detailed methodology explanation
# - Complete list of features and definitions
# - All statistical test results
# - Model hyperparameters and validation approach
# - Additional charts not in main presentation
# - Limitations and caveats
# - Suggestions for further analysis
#
# Save as 'data_appendix.pdf' or 'data_appendix.txt'
```

### Expected Outputs
- `executive_summary.txt` - 1-page overview
- 8 presentation-ready PNG images (numbered for sequence)
- `presentation_talking_points.txt` - Speaking notes
- `data_appendix.pdf/txt` - Supporting materials
- All charts polished, high-resolution, presentation-ready

---

## PHASE 8: Final Package Assembly

### Objective
Organize all outputs into clear, accessible structure for presentation and review.

### Tasks

#### Task 8.1: Create Output Directory Structure
```python
# Organize all files into logical folders:
#
# hackathon_output/
# ├── 1_data/
# │   ├── user_features.csv
# │   ├── user_features_engineered.csv
# │   └── na_user_churn_predictions.csv
# ├── 2_analysis/
# │   ├── segment_comparison_statistics.csv
# │   ├── statistical_test_results.csv
# │   ├── top_differentiators.csv
# │   └── eda_plots/ (all EDA visualizations)
# ├── 3_models/
# │   ├── model_performance_comparison.csv
# │   ├── logistic_regression_report.txt
# │   ├── random_forest_report.txt
# │   └── model_evaluation_plots/ (all model visualizations)
# ├── 4_insights/
# │   ├── key_findings_summary.txt
# │   ├── recommendations.csv
# │   ├── impact_estimation.csv
# │   └── user_segmentation_strategy.csv
# ├── 5_presentation/
# │   ├── executive_summary.txt
# │   ├── presentation_XX_name.png (all 8 slides)
# │   ├── presentation_talking_points.txt
# │   └── data_appendix.txt
# └── README.txt (guide to all files)
#
# Move/copy all files to appropriate folders
```

#### Task 8.2: Create Master README
```python
# Write comprehensive README.txt for output package:
#
# Include:
# - Project overview
# - Folder structure explanation
# - Key findings summary (3-4 sentences)
# - How to navigate the outputs
# - File descriptions for all major outputs
# - Contact/team information
# - Date and version
#
# Save as 'hackathon_output/README.txt'
```

#### Task 8.3: Create Quick Start Guide
```python
# Create concise guide for stakeholders:
#
# "START HERE" document that includes:
# - What is this project? (2 sentences)
# - Key findings (bullet points)
# - Top recommendations (bullet points)
# - Where to find detailed results (file paths)
# - How to view presentation materials
# - Who to contact for questions
#
# Save as 'hackathon_output/START_HERE.txt'
# Make this the first thing anyone sees
```

#### Task 8.4: Final Validation Checklist
```python
# Verify all deliverables are complete:
#
# Print checklist showing:
# ✓ Data files created (count)
# ✓ Analysis outputs complete (count)
# ✓ Models trained and evaluated (names)
# ✓ Visualizations generated (count)
# ✓ Insights documented (count)
# ✓ Presentation materials ready (count)
# ✓ File organization complete
# ✓ Documentation written
#
# List any missing or incomplete items
# Estimate total time spent on project
# Save as 'project_completion_checklist.txt'
```

### Expected Outputs
- Complete organized directory structure
- `README.txt` - Comprehensive guide
- `START_HERE.txt` - Quick orientation
- `project_completion_checklist.txt` - Validation report

---

## SUCCESS CRITERIA CHECKLIST

### Analysis Quality
- [ ] Comprehensive EDA comparing churned vs retained users
- [ ] Statistical tests showing significance of differences
- [ ] Clear visualizations highlighting key patterns
- [ ] Multiple behavioral dimensions analyzed

### Modeling Quality
- [ ] At least 2 models trained (baseline + advanced)
- [ ] Models properly evaluated with multiple metrics
- [ ] Feature importance extracted and interpreted
- [ ] NA users classified with risk scores

### Insights Quality
- [ ] Top differentiators clearly identified
- [ ] Insights translated into actionable recommendations
- [ ] Recommendations prioritized and quantified
- [ ] User segments defined for targeted action

### Presentation Quality
- [ ] Executive summary captures key points
- [ ] 8 polished presentation slides ready
- [ ] Clear narrative from problem to solution
- [ ] Expected impact quantified
- [ ] Speaking notes prepared

### Technical Quality
- [ ] Code runs without errors
- [ ] All outputs properly saved
- [ ] File organization logical and clear
- [ ] Documentation comprehensive

---

## TIPS FOR SUCCESS

### Time Management
- Spend 60% of time on analysis and insights, 40% on modeling
- Don't over-optimize models - interpretability matters more than 1% accuracy gain
- Create visualizations as you go, not at the end
- Have backup plan if something takes too long

### Communication
- Tell a story: problem → analysis → findings → solution
- Use simple language, avoid jargon
- Quantify impact wherever possible
- Anticipate questions about methodology

### Common Pitfalls to Avoid
- Don't spend too long on data cleaning (handle basics, move forward)
- Don't create 50 visualizations - focus on most impactful
- Don't just show model accuracy - explain what it means for business
- Don't present raw statistics - translate to business meaning

### Impressive Elements
- Clear quantification of business impact
- Specific, actionable recommendations
- User segmentation strategy
- Predictive risk scoring for NA users
- Professional, polished visualizations
- Evidence-based storytelling

---

## END OF GUIDE

This guide provides a comprehensive roadmap for completing the churn analysis hackathon using Claude Code. Follow the phases sequentially, adjust as needed based on actual data structure, and focus on delivering actionable insights over perfect models. Good luck!
