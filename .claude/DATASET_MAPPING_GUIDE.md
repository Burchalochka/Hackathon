# Dataset-to-Analysis Mapping Guide

## Quick Reference: What Events to Use for Each Analysis

This guide maps specific event types to the analyses you need to perform, making it easy for Claude Code to extract the right data.

---

## 1. USER SEGMENTATION

### Identifying User Types

#### Paying Users (Subscribers)
```python
# Users with this event have purchased subscription
event_type == 'sale_confirmation_success'
```

#### Churned Users
```python
# Users with subscription AND churn flag
event_type == 'sale_confirmation_success' 
AND is_churned == 'churned' or True
```

#### Retained Users
```python
# Users with subscription AND retained flag
event_type == 'sale_confirmation_success'
AND is_churned == 'retained' or False
```

#### Freemium Users (Never Purchased)
```python
# Users WITHOUT sale confirmation event
event_type != 'sale_confirmation_success' (for entire user history)
```

#### NA Users (Need to Classify)
```python
# Users where churn status is unknown
is_churned == 'NA' or NULL
```

---

## 2. ONBOARDING ANALYSIS

### Quiz Completion Metrics

#### Quiz Started
```python
event_type == 'quiz_question_onboarding_screen_view'
# Count distinct screen_names per user
```

#### Quiz Questions Answered
```python
event_type == 'quiz_question_continue_tap'
# Count per user = questions answered
```

#### Quiz Questions Skipped
```python
event_type == 'quiz_question_onboarding_skip_tap'
# Count per user = questions skipped
```

#### Onboarding Completion Rate
```python
# Calculate: questions_answered / (questions_answered + questions_skipped)
# OR: Count of continue_tap / Total quiz screens viewed
```

#### Time to Complete Onboarding
```python
# Time difference between:
first_event_time where event_type.contains('onboarding')
AND
last_event_time where event_type.contains('onboarding')
```

### Quiz Answers Analysis
```python
# Extract from event_properties['answers']
# For events: quiz_question_onboarding_screen_view
# Analyze answer patterns by segment
```

**User Goals** (from quiz):
- Extract where screen_name contains 'goals'
- Analyze: Entertainment, Education, Mental health, Cooking, etc.

**Assistance Preferences** (from quiz):
- Extract where screen_name contains 'assistance_type'
- Analyze: Direct answer, Simplified, With examples, Detailed, Step-by-step

**User Interests** (from quiz):
- Extract where screen_name contains 'interests'
- Analyze: Sports, Cooking, Technology, etc.

---

## 3. CONVERSION ANALYSIS

### Paywall Metrics

#### Paywall Views
```python
event_type == 'subscription_screen_view'
# Count per user
```

#### Paywall to Subscription Rate
```python
# Calculate: users with 'sale_confirmation_success' / users with 'subscription_screen_view'
```

#### Time to Subscription
```python
# Time difference between:
event_type == 'subscription_screen_view' (first occurrence)
AND
event_type == 'sale_confirmation_success'
```

#### Time from Install to Subscription
```python
# Time difference between:
install_date + install_time
AND
event_date + event_time where event_type == 'sale_confirmation_success'
```

---

## 4. ENGAGEMENT ANALYSIS

### Core Usage Metrics

#### Messages Sent
```python
event_type == 'send_message_tap'
# Count per user = total messages
```

#### Responses Received
```python
event_type == 'answer_received'
# Count per user = successful responses
```

#### Errors Encountered
```python
event_type == 'answer_error'
# Count per user = error count
```

#### Error Rate
```python
# Calculate: answer_error / (answer_received + answer_error)
```

### Session Analysis

#### Session Definition
```python
# Group events by user where time between events < 30 minutes
# Each group = one session
# Calculate: sessions per user, session length, messages per session
```

#### Days Active
```python
# Count distinct event_date per user
```

#### Messages Per Day
```python
# Calculate: total messages / days_active
```

#### First Activity Time
```python
# Time from install to first event (any event_type)
min(event_date + event_time) - (install_date + install_time)
```

#### Time to First Message
```python
# Time from install to first send_message_tap
first(event_date + event_time where event_type == 'send_message_tap') - install_date
```

---

## 5. FEATURE ADOPTION ANALYSIS

### Advanced Features

#### Advanced Model Usage
```python
event_type == 'advanced_model_tap'
# Binary: 1 if event exists for user, 0 otherwise
# Count: Total times switched to advanced model
# Extract model_type from event_properties
```

#### History Feature Usage
```python
event_type == 'history_tap'
# Binary: 1 if event exists for user, 0 otherwise
# Count: Total times opened history
```

#### History Engagement
```python
event_type == 'history_chat_tap'
# Count: Times user selected past conversation
```

### Feature Explorer Flag
```python
# User is feature explorer if:
(event_type == 'advanced_model_tap' OR event_type == 'history_tap')
# Binary flag per user
```

---

## 6. QUALITY & SATISFACTION ANALYSIS

### User Feedback

#### Positive Feedback
```python
event_type == 'answer_like_tap'
# Count per user
```

#### Negative Feedback
```python
event_type == 'answer_dislike_tap'
# Count per user
```

#### Net Feedback Score
```python
# Calculate: answer_like_tap - answer_dislike_tap
```

#### Satisfaction Rate
```python
# Calculate: answer_like_tap / (answer_like_tap + answer_dislike_tap)
```

#### Feedback Given Flag
```python
# Binary: 1 if user gave any feedback (like OR dislike)
```

### Error Analysis

#### Error Count
```python
event_type == 'answer_error'
# Count per user
```

#### Error Rate
```python
# Calculate: answer_error / total_interactions
# Where total_interactions = answer_received + answer_error
```

#### Had Errors Flag
```python
# Binary: 1 if error_count > 0
```

---

## 7. EARLY BEHAVIOR ANALYSIS (First 7 Days)

Critical predictor of retention!

### Early Engagement Metrics

#### Early Messages
```python
# Count send_message_tap where:
event_date <= (install_date + 7 days)
```

#### Early Days Active
```python
# Count distinct event_date where:
event_date <= (install_date + 7 days)
```

#### Early Sessions
```python
# Count sessions where:
session_start_date <= (install_date + 7 days)
```

#### Early Engagement Rate
```python
# Calculate: early_days_active / 7
```

#### Quick Subscriber
```python
# Binary: 1 if sale_confirmation_success occurred within 3 days of install
```

#### Immediate User
```python
# Binary: 1 if first send_message_tap within 1 hour of install
```

---

## 8. CHURN ANALYSIS

### Churn Timing

#### Days to Churn
```python
# For churned users, calculate:
# (Last activity date) - (sale_confirmation_success date)
# OR use data cutoff date if no explicit cancel event
```

#### Last Activity Before Churn
```python
# For churned users:
max(event_date + event_time)
# Then calculate days since subscription
```

#### Activity in Last Week Before Churn
```python
# For churned users:
# Count events in 7 days before last activity
# Compare to their average activity
```

### Recency Metrics (All Users)

#### Days Since Last Activity
```python
# Calculate: data_cutoff_date - max(event_date)
```

#### Inactive Last 7 Days
```python
# Binary: 1 if no events in last 7 days
# (but had events before)
```

#### Inactive Last 14 Days
```python
# Binary: 1 if no events in last 14 days
```

---

## 9. TEMPORAL PATTERN ANALYSIS

### User Lifecycle

#### Install to First Action
```python
first_event_time - (install_date + install_time)
```

#### Install to First Message
```python
first(send_message_tap timestamp) - install_timestamp
```

#### Install to Onboarding Complete
```python
last(onboarding event timestamp) - install_timestamp
```

#### Install to Subscription
```python
sale_confirmation_success timestamp - install_timestamp
```

#### Subscription to Churn
```python
last_activity_timestamp - sale_confirmation_success timestamp
```

### Activity Patterns

#### Daily Activity Distribution
```python
# For each user, count events per day
# Create histogram of daily activity
# Compare churned vs retained
```

#### Weekly Activity Trend
```python
# Group events by week since install
# Track message count per week
# Identify decline patterns
```

---

## 10. EVENT SEQUENCE ANALYSIS

### Critical Event Sequences

#### Onboarding → Paywall → Purchase
```python
# Track time between:
1. Last onboarding event
2. First subscription_screen_view
3. sale_confirmation_success

# Calculate conversion at each step
```

#### Message → Error → Churn
```python
# Identify users who:
1. Send message (send_message_tap)
2. Receive error (answer_error)
3. Churn shortly after

# Analyze: Does error frequency predict churn?
```

#### Paywall → Exit (No Purchase)
```python
# Users who:
1. View subscription_screen_view
2. Do NOT have sale_confirmation_success
3. Stop engaging

# Analyze: What happened in their session?
```

---

## EVENT PROPERTY EXTRACTION GUIDE

### Parsing event_properties

The `event_properties` column likely contains JSON or dictionary data. Here's what to extract:

#### For Quiz Events
```python
# event_properties structure (example):
{
  "screen_name": "goals_screen",
  "answers": ["Entertainment", "Education"]
}

# Extract:
- screen_name → Which quiz question
- answers → User's selections
```

#### For Model Events
```python
# event_properties structure (example):
{
  "model_type": "advanced"  # or "basic"
}

# Extract:
- model_type → Which AI model selected
```

#### For Screen Events
```python
# event_properties structure (example):
{
  "screen_name": "main_screen"
}

# Extract:
- screen_name → Which screen viewed
```

---

## CALCULATED FEATURES FORMULAS

### Engagement Features

```python
# Engagement Intensity
messages_per_day = total_messages / days_active

# Engagement Consistency
engagement_consistency = days_active / lifetime_days

# Session Frequency
sessions_per_week = (total_sessions / lifetime_days) * 7

# Message Density
messages_per_session = total_messages / total_sessions
```

### Quality Features

```python
# Error Rate
error_rate = answer_error_count / (answer_received_count + answer_error_count)

# Satisfaction Score
satisfaction_score = (answer_like_count - answer_dislike_count) / total_responses

# Feedback Rate
feedback_rate = (answer_like_count + answer_dislike_count) / total_responses
```

### Conversion Features

```python
# Subscription Speed Score (higher = faster conversion)
subscription_speed = 1 / (days_to_subscription + 1)

# Paywall Effectiveness
paywall_views_to_conversion = paywall_views / (1 if subscribed else infinity)
```

### Behavioral Scores

```python
# Feature Exploration Score
feature_exploration = (advanced_model_used + history_used) / 2

# Onboarding Quality Score
onboarding_quality = (completion_rate * 0.5) + 
                     ((1 - skip_rate) * 0.3) + 
                     ((1 - normalized_time_to_complete) * 0.2)

# Activation Score
activation_score = (early_engagement_rate * 0.5) + 
                   (quick_subscriber * 0.3) + 
                   (immediate_user * 0.2)
```

---

## COMMON AGGREGATION PATTERNS

### Per User Aggregations

```python
# Group by user_id and calculate:

# COUNT aggregations:
- total_events = count(*)
- total_messages = count(event_type == 'send_message_tap')
- total_errors = count(event_type == 'answer_error')
- paywall_views = count(event_type == 'subscription_screen_view')

# BINARY aggregations (0 or 1):
- has_subscription = max(event_type == 'sale_confirmation_success')
- used_advanced_model = max(event_type == 'advanced_model_tap')
- opened_history = max(event_type == 'history_tap')

# DATE aggregations:
- first_activity = min(event_date)
- last_activity = max(event_date)
- lifetime_days = (max(event_date) - min(event_date)).days + 1
- days_active = count(distinct event_date)

# TIME aggregations:
- time_to_first_message = min(event_time where send_message_tap) - install_time
- time_to_subscription = (subscription_time - install_time)
```

---

## DATA VALIDATION QUERIES

### Check Data Integrity

```python
# 1. Verify subscription logic
# Users with sale_confirmation_success should have subscription_screen_view first
SELECT user_id 
WHERE has_sale_confirmation = 1 
AND has_subscription_screen_view = 0

# 2. Verify churn logic
# Churned users should have sale_confirmation_success
SELECT user_id
WHERE is_churned = 'churned'
AND has_sale_confirmation = 0

# 3. Check event ordering
# event_counter should be sequential per user
SELECT user_id, event_counter
ORDER BY user_id, event_counter
# Check for gaps or duplicates

# 4. Verify temporal logic
# Event dates should be >= install_date
SELECT user_id
WHERE event_date < install_date
```

---

## PRIORITY EVENT TYPES FOR ANALYSIS

### Most Important Events (Focus Here First)

1. **`sale_confirmation_success`** - Defines paying users
2. **`send_message_tap`** - Core engagement metric
3. **`answer_error`** - Quality/churn indicator
4. **`quiz_question_continue_tap`** - Onboarding completion
5. **`advanced_model_tap`** - Feature adoption
6. **`answer_like_tap` / `answer_dislike_tap`** - Satisfaction

### Secondary Events (Important but Less Critical)

7. **`subscription_screen_view`** - Conversion funnel
8. **`history_tap`** - Feature usage
9. **`quiz_question_onboarding_skip_tap`** - Onboarding friction
10. **`answer_received`** - Successful interactions

### Contextual Events (Nice to Have)

11. **Screen view events** - Navigation patterns
12. **`history_chat_tap`** - Re-engagement
13. **`open_chat_tap`** - Session starts

---

## QUICK START: Essential Queries for Claude Code

### 1. Create User-Level Dataset
```python
# Start with these aggregations per user:
- Total messages sent
- Days active
- Error count
- Has subscription (binary)
- Churn status
- Advanced model used (binary)
- Early messages (first 7 days)
- Time to subscription (if applicable)
```

### 2. Filter to Subscribers
```python
# For churn analysis, focus on users where:
user_id IN (SELECT user_id WHERE event_type == 'sale_confirmation_success')
```

### 3. Compare Segments
```python
# Group by is_churned and calculate means for:
- messages_per_day
- error_rate
- days_active
- early_engagement
- feature_adoption_rate
```

### 4. Build Model Features
```python
# Combine into single feature set:
- All engagement metrics
- All onboarding metrics
- All quality metrics
- All behavioral flags
- Early behavior signals
```

---

## FINAL TIPS

### When Using Claude Code

1. **Start Simple**: Load data → Create basic user features → Compare segments
2. **Validate Early**: Check that aggregations make sense before building complex features
3. **Focus on Subscribers**: Most analyses should filter to users with `sale_confirmation_success`
4. **Exclude NA Initially**: Build model on churned vs retained, then predict NA
5. **Check Event Sequences**: Verify logical order (onboarding → paywall → subscription)
6. **Parse Properties**: Event properties need JSON parsing for screen_name, answers, model_type

### Common Pitfalls to Avoid

- ❌ Don't include non-subscribers in churn analysis (they can't churn if they never subscribed)
- ❌ Don't forget to filter by date ranges for "early behavior" metrics
- ❌ Don't count events without verifying they're the right type
- ❌ Don't ignore event_properties - critical data is there
- ❌ Don't forget to handle users with very few events (new users)

---

**This mapping guide should be your first reference when Claude Code asks "which events should I use for X?"**

