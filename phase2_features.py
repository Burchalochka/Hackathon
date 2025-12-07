import pandas as pd
import numpy as np
import json
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

print("="*80)
print("PHASE 2: USER-LEVEL FEATURE ENGINEERING")
print("="*80)

# Load the dataset
print("\n[2.0] Loading dataset...")
df = pd.read_csv('dataframe.csv')

# Convert dates to datetime
df['event_date'] = pd.to_datetime(df['event_date'], errors='coerce')
df['event_time'] = pd.to_datetime(df['event_time'], errors='coerce')
df['install_date'] = pd.to_datetime(df['install_date'], errors='coerce')
df['install_time'] = pd.to_datetime(df['install_time'], errors='coerce')

# Create timestamp columns
df['event_timestamp'] = df['event_time']
df['install_timestamp'] = df['install_time']

print(f"Loaded {len(df):,} events for {df['user_id'].nunique():,} users")

# Note: is_churned values are 0.0 (retained), 1.0 (churned), 2.0 (NA/unknown), or NaN
# We'll map these appropriately

print("\n[2.1] Creating Engagement Metrics...")

# Basic engagement metrics
engagement = df.groupby('user_id').agg({
    'event_counter': 'count',  # Total events
    'event_date': ['min', 'max', 'nunique'],  # Date range and active days
    'event_timestamp': ['min', 'max']
}).reset_index()

engagement.columns = ['user_id', 'total_events', 'first_activity_date',
                      'last_activity_date', 'days_active', 'first_timestamp', 'last_timestamp']

# Calculate lifetime days
engagement['lifetime_days'] = (engagement['last_activity_date'] -
                                engagement['first_activity_date']).dt.days + 1
engagement['lifetime_days'] = engagement['lifetime_days'].clip(lower=1)  # Avoid division by zero

# Message-specific metrics
messages = df[df['event_type'] == 'send_message_tap'].groupby('user_id').size().reset_index(name='total_messages')
responses = df[df['event_type'] == 'answer_received'].groupby('user_id').size().reset_index(name='total_responses')

engagement = engagement.merge(messages, on='user_id', how='left')
engagement = engagement.merge(responses, on='user_id', how='left')
engagement['total_messages'] = engagement['total_messages'].fillna(0)
engagement['total_responses'] = engagement['total_responses'].fillna(0)

# Calculate derived metrics
engagement['messages_per_day'] = engagement['total_messages'] / engagement['days_active']
engagement['engagement_consistency'] = engagement['days_active'] / engagement['lifetime_days']

# Session calculation (events within 30 minutes = same session)
print("   Calculating sessions...")
def calculate_sessions(user_df):
    user_df = user_df.sort_values('event_timestamp')
    user_df['time_diff'] = user_df['event_timestamp'].diff()
    user_df['new_session'] = (user_df['time_diff'] > pd.Timedelta(minutes=30)) | (user_df['time_diff'].isna())
    return user_df['new_session'].sum()

sessions = df.groupby('user_id').apply(calculate_sessions).reset_index(name='total_sessions')
engagement = engagement.merge(sessions, on='user_id', how='left')
engagement['total_sessions'] = engagement['total_sessions'].fillna(1).clip(lower=1)

engagement['messages_per_session'] = engagement['total_messages'] / engagement['total_sessions']
engagement['sessions_per_week'] = (engagement['total_sessions'] / engagement['lifetime_days']) * 7

print(f"   Created {len(engagement.columns)-1} engagement metrics")

print("\n[2.2] Creating Onboarding Metrics...")

# Onboarding metrics
onboarding_screens = df[df['event_type'] == 'quiz_question_onboarding_screen_view'].groupby('user_id').size()
onboarding_continue = df[df['event_type'] == 'quiz_question_continue_tap'].groupby('user_id').size()
onboarding_skip = df[df['event_type'] == 'quiz_question_onboarding_skip_tap'].groupby('user_id').size()

onboarding = pd.DataFrame({
    'user_id': engagement['user_id'],
    'onboarding_screens_viewed': 0,
    'onboarding_steps_completed': 0,
    'onboarding_skip_count': 0
})

onboarding.loc[onboarding['user_id'].isin(onboarding_screens.index), 'onboarding_screens_viewed'] = \
    onboarding['user_id'].map(onboarding_screens).fillna(0)
onboarding.loc[onboarding['user_id'].isin(onboarding_continue.index), 'onboarding_steps_completed'] = \
    onboarding['user_id'].map(onboarding_continue).fillna(0)
onboarding.loc[onboarding['user_id'].isin(onboarding_skip.index), 'onboarding_skip_count'] = \
    onboarding['user_id'].map(onboarding_skip).fillna(0)

onboarding['onboarding_started'] = (onboarding['onboarding_screens_viewed'] > 0).astype(int)
onboarding['onboarding_completed'] = (onboarding['onboarding_steps_completed'] >= 3).astype(int)
onboarding['onboarding_completion_rate'] = onboarding['onboarding_steps_completed'] / \
                                             (onboarding['onboarding_steps_completed'] + onboarding['onboarding_skip_count']).clip(lower=1)

# Time to complete onboarding
def get_onboarding_time(user_df):
    onb_events = user_df[user_df['event_type'].str.contains('onboarding', na=False)]
    if len(onb_events) > 1:
        return (onb_events['event_timestamp'].max() - onb_events['event_timestamp'].min()).total_seconds() / 60
    return np.nan

onboarding_time = df.groupby('user_id').apply(get_onboarding_time).reset_index(name='time_to_complete_onboarding_minutes')
onboarding = onboarding.merge(onboarding_time, on='user_id', how='left')

print(f"   Created {len(onboarding.columns)-1} onboarding metrics")

print("\n[2.3] Creating Conversion & Subscription Metrics...")

# Paywall and subscription metrics
paywall_views = df[df['event_type'] == 'subscription_screen_view'].groupby('user_id').size().reset_index(name='paywall_views')
has_subscription = df[df['event_type'] == 'sale_confirmation_success']['user_id'].unique()

subscription = pd.DataFrame({
    'user_id': engagement['user_id'],
    'paywall_views': 0,
    'is_subscriber': 0,
    'subscription_date': pd.NaT,
    'time_to_subscription_days': np.nan
})

subscription.loc[subscription['user_id'].isin(paywall_views['user_id']), 'paywall_views'] = \
    subscription['user_id'].map(dict(zip(paywall_views['user_id'], paywall_views['paywall_views']))).fillna(0)

subscription.loc[subscription['user_id'].isin(has_subscription), 'is_subscriber'] = 1

# Get subscription date
sub_dates = df[df['event_type'] == 'sale_confirmation_success'].groupby('user_id')['event_timestamp'].min()
subscription.loc[subscription['user_id'].isin(sub_dates.index), 'subscription_date'] = \
    subscription['user_id'].map(sub_dates)

# Calculate time to subscription
install_dates_dict = df.groupby('user_id')['install_timestamp'].first().to_dict()

# Initialize column
subscription['time_to_subscription_days'] = np.nan

# Calculate for each subscriber
for idx, row in subscription[subscription['is_subscriber'] == 1].iterrows():
    user_id = row['user_id']
    if pd.notna(row['subscription_date']) and user_id in install_dates_dict:
        install_ts = install_dates_dict[user_id]
        if pd.notna(install_ts):
            diff_seconds = (row['subscription_date'] - install_ts).total_seconds()
            subscription.at[idx, 'time_to_subscription_days'] = diff_seconds / 86400

subscription['subscribed_in_trial'] = (subscription['time_to_subscription_days'] <= 7).fillna(0).astype(int)
subscription.loc[subscription['is_subscriber'] == 0, 'subscribed_in_trial'] = 0

print(f"   Created {len(subscription.columns)-1} subscription metrics")

print("\n[2.4] Creating Feature Usage Metrics...")

# Advanced features
advanced_model_users = df[df['event_type'] == 'advanced_model_tap']['user_id'].unique()
advanced_model_count = df[df['event_type'] == 'advanced_model_tap'].groupby('user_id').size()

history_users = df[df['event_type'] == 'history_tap']['user_id'].unique()
history_count = df[df['event_type'] == 'history_tap'].groupby('user_id').size()

features = pd.DataFrame({
    'user_id': engagement['user_id'],
    'advanced_model_used': 0,
    'advanced_model_count': 0,
    'history_opened': 0,
    'history_open_count': 0
})

features.loc[features['user_id'].isin(advanced_model_users), 'advanced_model_used'] = 1
features.loc[features['user_id'].isin(advanced_model_users), 'advanced_model_count'] = \
    features['user_id'].map(advanced_model_count).fillna(0)

features.loc[features['user_id'].isin(history_users), 'history_opened'] = 1
features.loc[features['user_id'].isin(history_users), 'history_open_count'] = \
    features['user_id'].map(history_count).fillna(0)

# Feedback metrics
likes = df[df['event_type'] == 'answer_like_tap'].groupby('user_id').size()
dislikes = df[df['event_type'] == 'answer_dislike_tap'].groupby('user_id').size()

features['total_likes'] = features['user_id'].map(likes).fillna(0)
features['total_dislikes'] = features['user_id'].map(dislikes).fillna(0)
features['feedback_given'] = ((features['total_likes'] + features['total_dislikes']) > 0).astype(int)
features['net_feedback_score'] = features['total_likes'] - features['total_dislikes']

# Error metrics
errors = df[df['event_type'] == 'answer_error'].groupby('user_id').size()
features['error_count'] = features['user_id'].map(errors).fillna(0)
features['had_errors'] = (features['error_count'] > 0).astype(int)

print(f"   Created {len(features.columns)-1} feature usage metrics")

print("\n[2.5] Creating Churn Metrics...")

# Get churn status from the original dataframe (per user)
user_churn = df.groupby('user_id')['is_churned'].first().reset_index()

churn_metrics = pd.DataFrame({
    'user_id': engagement['user_id'],
    'is_churned_raw': np.nan,
    'churn_status': 'NA'
})

churn_metrics['is_churned_raw'] = churn_metrics['user_id'].map(dict(zip(user_churn['user_id'], user_churn['is_churned'])))

# Map: 0.0 = retained, 1.0 = churned, 2.0 or NaN = NA
churn_metrics.loc[churn_metrics['is_churned_raw'] == 0.0, 'churn_status'] = 'retained'
churn_metrics.loc[churn_metrics['is_churned_raw'] == 1.0, 'churn_status'] = 'churned'
churn_metrics['is_churned'] = churn_metrics['is_churned_raw'].apply(lambda x: 1 if x == 1.0 else (0 if x == 0.0 else np.nan))

# Calculate recency metrics
cutoff_date = df['event_date'].max()
churn_metrics = churn_metrics.merge(engagement[['user_id', 'last_activity_date']], on='user_id')
churn_metrics['days_since_last_activity'] = (cutoff_date - churn_metrics['last_activity_date']).dt.days
churn_metrics['inactive_last_7days'] = (churn_metrics['days_since_last_activity'] > 7).astype(int)
churn_metrics['inactive_last_14days'] = (churn_metrics['days_since_last_activity'] > 14).astype(int)

churn_metrics = churn_metrics.drop(['last_activity_date'], axis=1)

print(f"   Created {len(churn_metrics.columns)-1} churn metrics")

print("\n[2.6] Creating Early Behavior Metrics (First 7 Days)...")

# Early behavior (first 7 days)
def calculate_early_metrics(user_df):
    install_date = user_df['install_date'].iloc[0]
    early_cutoff = install_date + pd.Timedelta(days=7)

    early_df = user_df[user_df['event_date'] <= early_cutoff]

    early_messages = len(early_df[early_df['event_type'] == 'send_message_tap'])
    early_days = early_df['event_date'].nunique()
    early_sessions = calculate_sessions(early_df) if len(early_df) > 0 else 0

    # Time to first message
    first_message = user_df[user_df['event_type'] == 'send_message_tap']
    if len(first_message) > 0:
        time_to_first = (first_message['event_timestamp'].min() - user_df['install_timestamp'].iloc[0]).total_seconds() / 3600
        immediate_user = 1 if time_to_first <= 1 else 0
    else:
        time_to_first = np.nan
        immediate_user = 0

    return pd.Series({
        'early_messages': early_messages,
        'early_days_active': early_days,
        'early_sessions': early_sessions,
        'early_engagement_rate': early_days / 7,
        'time_to_first_message_hours': time_to_first,
        'immediate_user': immediate_user
    })

print("   Calculating early behavior for each user...")
early = df.groupby('user_id').apply(calculate_early_metrics).reset_index()

# Quick subscriber flag
early = early.merge(subscription[['user_id', 'time_to_subscription_days']], on='user_id', how='left')
early['quick_subscriber'] = (early['time_to_subscription_days'] <= 3).astype(int)
early['quick_subscriber'] = early['quick_subscriber'].fillna(0)
early = early.drop(['time_to_subscription_days'], axis=1)

print(f"   Created {len(early.columns)-1} early behavior metrics")

print("\n[2.7] Combining All Features...")

# Merge all feature sets
user_features = engagement.copy()
user_features = user_features.merge(onboarding.drop(['user_id'], axis=1), left_index=True, right_index=True)
user_features = user_features.merge(subscription.drop(['user_id'], axis=1), left_index=True, right_index=True)
user_features = user_features.merge(features.drop(['user_id'], axis=1), left_index=True, right_index=True)
user_features = user_features.merge(churn_metrics.drop(['user_id'], axis=1), left_index=True, right_index=True)
user_features = user_features.merge(early.drop(['user_id'], axis=1), left_index=True, right_index=True)

# Calculate error rate
user_features['error_rate'] = user_features['error_count'] / (user_features['total_messages'] + 1)  # Avoid div by zero

print(f"\nFinal feature set shape: {user_features.shape}")
print(f"Total features: {len(user_features.columns)-1}")

print("\n[2.8] Data Quality Check...")
print("\nMissing values in key features:")
missing_summary = user_features.isnull().sum()
print(missing_summary[missing_summary > 0].sort_values(ascending=False))

print("\n[2.9] Summary Statistics...")
print(user_features.describe().T)

print("\n[2.10] Saving user features...")
user_features.to_csv('outputs/user_features.csv', index=False)
print("Saved: outputs/user_features.csv")

# Save summary statistics
summary_stats = user_features.describe().T
summary_stats.to_csv('outputs/feature_summary_statistics.csv')
print("Saved: outputs/feature_summary_statistics.csv")

print("\n[2.11] Segment Breakdown...")
print("\nUser counts by churn status:")
print(user_features['churn_status'].value_counts())

print("\nSubscriber breakdown:")
print(f"Total subscribers: {user_features['is_subscriber'].sum():,}")
print(f"Non-subscribers: {(user_features['is_subscriber'] == 0).sum():,}")

print("\nChurned/Retained among subscribers:")
subscriber_churn = user_features[user_features['is_subscriber'] == 1]['churn_status'].value_counts()
print(subscriber_churn)

print("\n" + "="*80)
print("PHASE 2 COMPLETE")
print("="*80)
print(f"\nCreated user-level features for {len(user_features)} users")
print(f"Total features engineered: {len(user_features.columns) - 1}")
