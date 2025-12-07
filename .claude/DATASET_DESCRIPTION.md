# Dataset Description - AI Assistant App Churn Analysis

## Overview

This dataset contains user event data from a mobile AI assistant application. The app provides personalized recommendations and answers user queries through an AI-powered chat interface. Users complete an onboarding quiz upon first launch and must purchase a subscription (weekly with trial or annual without trial) to access features.

---

## Business Context

### Application Features
- **AI Assistant Chat**: Users can ask questions and receive AI-powered responses
- **Model Types**: Basic and Advanced AI models available
- **History**: Users can access previous chat conversations
- **Personalization**: Onboarding quiz collects user preferences, goals, and interests

### Subscription Model
- **Weekly Plan**: Includes free trial period
- **Annual Plan**: No trial period
- **Cancellation**: Users can cancel anytime
  - During trial: No charges applied
  - During paid period: No refunds, but future payments stop

### Churn Definition
Users who have canceled their subscription after initially purchasing premium access.

---

## Dataset Structure

### Main Columns

| Column Name | Data Type | Description |
|------------|-----------|-------------|
| `user_id` | String | Unique identifier for each user |
| `install_date` | Date | Date when user installed the application |
| `install_time` | Time | Time when user installed the application |
| `event_counter` | Integer | Sequential counter of events for each user |
| `event_type` | String | Type of event performed by the user (see Event Types below) |
| `event_date` | Date | Date when the event occurred |
| `event_time` | Time | Time when the event occurred |
| `event_properties` | JSON/Dict | Additional properties specific to each event type |
| `is_churned` | String/Boolean | Churn status: 'churned', 'retained', or 'NA' |

---

## Event Types & Descriptions

### 1. Onboarding Events

#### Quiz Events
- **`quiz_question_onboarding_screen_view`**
  - Description: User views a quiz question screen during onboarding
  - Event Properties: `screen_name`, `answers`
  - Purpose: Collects user preferences, goals, interests, and lifestyle

- **`quiz_question_onboarding_skip_tap`**
  - Description: User skips a quiz question
  - Event Properties: `screen_name`
  - Significance: May indicate lower engagement or unwillingness to share information

- **`quiz_question_continue_tap`**
  - Description: User proceeds to next screen after answering quiz question
  - Event Properties: `screen_name`
  - Significance: Indicates progression through onboarding

**Quiz Question Types** (based on screenshots):
1. **Goals**: "What are your main goals with Assist?"
   - Options: Entertainment, Education, Mental health support, Cooking, Content creation, Social media, Research, Language learning, Business purposes, Essay writing, Coding assistance, "None of this"

2. **Assistance Type**: "What type of assistance do you prefer?"
   - Options: Direct answer, Simplified explanation, Answer with examples, Detailed explanation, Step-by-step guidance

3. **Interests**: "Choose your interests"
   - Options: Sports & Fitness, Cooking & Baking, Outdoor & Adventure, Art & Crafts, Reading & Literature, DIY, Music, Writing, Dance, Family & Kids, Movies & TV Shows, Gardening, Animals & Pets, Technology & Gadgets, History & Culture, Travel & Exploration, Fashion & Beauty, Business & Finance, Home & Interior, Cars & Motorcycles, Video Games, Wellness & Meditation, Learning & Development, "Prefer not to answer"

#### General Onboarding Screens
- **`[screen_number]_onboarding_screen_view`**
  - Description: User views an onboarding screen (numbered sequence)
  - Event Properties: `screen_number`
  - Examples: Information screens about app features, benefits

- **`[screen_number]_onboarding_continue_tap`**
  - Description: User taps continue on an onboarding screen
  - Event Properties: `screen_number`
  - Significance: Progression through onboarding flow

**Onboarding Screen Examples** (based on screenshots):
- Feature showcase: "Ask AI Assistant About Anything"
- Value propositions: "The Power of AI in your pocket"
- Social proof: "1M+ HAPPY USERS" with ratings

---

### 2. Monetization Events

#### Paywall / Subscription
- **`subscription_screen_view`**
  - Description: User views the payment screen / paywall
  - Purpose: Critical conversion point
  - Screen shows:
    - Premium features (Unlimited chat messages, Fast GPT-4 mode, More detailed answers, No annoying ads)
    - Subscription options (YEARLY ACCESS and 7-DAY TRIAL)
    - Free trial toggle

- **`sale_confirmation_success`**
  - Description: Premium access activated (successful purchase)
  - Significance: User has converted to paying customer
  - This is a critical event for identifying subscribers

**Subscription Options** (from screenshot):
- **YEARLY ACCESS**: $39.99/year → $0.96 per week (Best Offer)
- **7-DAY TRIAL**: Free trial enabled → then $7.99 per week
- "NO PAYMENT NOW" indicator during trial

---

### 3. Main App Usage Events

#### Main Screen
- **`main_screen_view`**
  - Description: User views the main chat interface
  - Screen features:
    - Greeting message
    - Daily relevant topics/recommendations
    - Chat input field
    - Navigation to Chat and History

#### Model Selection
- **`advanced_model_tap`**
  - Description: User switches to advanced AI model (e.g., GPT-4)
  - Event Properties: `model_type`
  - Significance: Feature adoption indicator, advanced feature usage
  - Model options visible: Basic vs. Advanced

---

### 4. Chat Interaction Events

#### Chat Session
- **`chat_screen_view`**
  - Description: User views the chat interface
  - Shows active conversation screen

- **`open_chat_tap`**
  - Description: User initiates a new chat or opens chat interface
  - Significance: Start of engagement session

- **`send_message_tap`**
  - Description: User sends a message in the chat
  - Significance: Core engagement metric
  - This is the primary value action in the app

#### AI Response Events
- **`answer_received`**
  - Description: User successfully receives a response from AI
  - Significance: Successful interaction completion

- **`answer_error`**
  - Description: User receives an error instead of a response
  - Significance: Negative experience, potential churn indicator
  - Critical quality metric

#### Feedback Events
- **`answer_like_tap`**
  - Description: User likes/gives positive feedback on a response
  - Significance: Satisfaction indicator

- **`answer_dislike_tap`**
  - Description: User dislikes/gives negative feedback on a response
  - Significance: Dissatisfaction indicator, quality concern

---

### 5. History/Navigation Events

#### History Menu
- **`history_tap`**
  - Description: User opens the history menu
  - Significance: Feature engagement, return to previous conversations

- **`history_screen_view`**
  - Description: User views the history menu screen
  - Shows: Recent conversations with timestamps and topics

- **`history_chat_tap`**
  - Description: User selects a specific chat from history
  - Significance: Re-engagement with past content

- **`history_close_tap`**
  - Description: User closes the history menu
  - Returns to main interface

---

## Event Properties Details

### Important Event Properties

#### `screen_name`
- **Used in**: Quiz events, onboarding events
- **Format**: String describing the screen type
- **Examples**: "goals_screen", "interests_screen", "assistance_type_screen"

#### `answers`
- **Used in**: Quiz question events
- **Format**: String or list of selected options
- **Examples**: "Entertainment", "Direct answer", "Sports & Fitness"
- **Significance**: User preferences and interests for personalization

#### `model_type`
- **Used in**: `advanced_model_tap` event
- **Format**: String
- **Values**: "basic" (likely GPT-3.5), "advanced" (likely GPT-4)
- **Significance**: Feature adoption indicator

---

## User Segments

Based on the `is_churned` column, users are classified into:

### 1. **Churned Users** (`is_churned = 'churned'` or `True`)
- Purchased premium subscription
- Later canceled their subscription
- Analysis focus: Understanding why they left

### 2. **Retained Users** (`is_churned = 'retained'` or `False`)
- Purchased premium subscription
- Still maintaining active subscription
- Analysis focus: Understanding success patterns

### 3. **NA Users** (`is_churned = 'NA'` or `NULL`)
- Status unclear (could be freemium users, recent subscribers, or users who haven't reached decision point)
- Analysis focus: Predict churn risk
- **Task**: Classify these users using predictive model

### 4. **Freemium Users** (Inferred)
- Users who haven't purchased subscription
- May have `sale_confirmation_success` event absent
- Viewed `subscription_screen_view` but didn't convert

---

## Key Metrics & Conversion Funnel

### User Journey Funnel
```
Install → Onboarding Quiz → Feature Showcase → Paywall → Purchase → Usage → Retention/Churn
```

### Critical Conversion Points
1. **Onboarding Completion**: `quiz_question_continue_tap` events
2. **Paywall View**: `subscription_screen_view`
3. **Purchase**: `sale_confirmation_success`
4. **First Message**: `send_message_tap`
5. **Feature Adoption**: `advanced_model_tap`, `history_tap`

### Engagement Metrics (Calculable)
- Messages sent per user: Count of `send_message_tap`
- Response success rate: `answer_received` / (`answer_received` + `answer_error`)
- Feature adoption rate: % users with `advanced_model_tap` or `history_tap`
- Onboarding completion: % users completing all quiz questions
- Satisfaction score: `answer_like_tap` - `answer_dislike_tap`

### Quality Metrics
- Error rate: `answer_error` / total responses
- Feedback ratio: (`answer_like_tap` + `answer_dislike_tap`) / `answer_received`
- Net satisfaction: (`answer_like_tap` - `answer_dislike_tap`) / total responses

---

## Analysis Objectives

### Primary Goals
1. **Behavioral Segmentation**: Describe differences between churned, retained, and freemium users
2. **Churn Prediction**: Classify NA users based on behavior patterns
3. **Actionable Insights**: Recommend product changes to reduce churn

### Key Questions to Answer
- Do churned users complete onboarding differently?
- Do churned users engage less in early days?
- Do churned users encounter more errors?
- Do churned users adopt advanced features less?
- What's the optimal engagement pattern for retention?
- When do users typically churn after subscription?

### Expected Analyses

#### Onboarding Analysis
- Completion rates by segment
- Skip patterns and their impact
- Quiz answer patterns by segment
- Time to complete onboarding

#### Engagement Analysis
- Message frequency by segment
- Session patterns
- Time to first message
- Early engagement (first 7 days) patterns

#### Feature Adoption
- Advanced model usage rates
- History feature usage
- Correlation with retention

#### Quality Analysis
- Error rates by segment
- Feedback patterns (likes vs dislikes)
- Error impact on churn

#### Temporal Patterns
- Time to subscription
- Time to churn
- Activity decline patterns before churn

---

## Data Quality Considerations

### Expected Data Characteristics
- **Event Sequence**: Events should be ordered by `event_counter` for each user
- **Temporal Logic**: `event_date`/`event_time` should follow chronological order
- **Subscription Logic**: `sale_confirmation_success` should occur after `subscription_screen_view`
- **Chat Logic**: `answer_received` or `answer_error` should follow `send_message_tap`

### Potential Data Issues to Check
- Missing `event_properties` for events that require them
- Orphaned events (e.g., `answer_received` without `send_message_tap`)
- Duplicate events (same `event_counter` for same user)
- Invalid dates/times
- Users with only install event (never engaged)
- NA churn status for users with `sale_confirmation_success`

---

## Feature Engineering Opportunities

### User-Level Features
- **Engagement**: Total messages, days active, messages per day, session count
- **Onboarding**: Completion rate, skip count, time to complete, answer diversity
- **Conversion**: Time to subscription, paywall views before purchase
- **Quality**: Error rate, net feedback score, error recovery patterns
- **Feature Usage**: Advanced model adoption, history usage frequency
- **Early Behavior**: First 7 days activity, time to first message, quick engagement
- **Temporal**: Days to churn, recency, activity consistency

### Behavioral Flags
- Power user (high message volume)
- Feature explorer (tried advanced features)
- Struggling user (high error rate)
- Quick converter (fast subscription)
- At-risk (declining activity)

---

## Expected Outcomes

### Deliverables
1. **Descriptive Statistics**: Comparison tables for all segments
2. **Visualizations**: Charts showing behavioral differences
3. **Predictive Model**: Churn classifier with feature importance
4. **Risk Scores**: Churn probability for NA users
5. **Recommendations**: Specific product changes to reduce churn

### Success Criteria
- Clear identification of top 5 behavioral differentiators
- Predictive model with >75% accuracy
- Actionable recommendations with estimated impact
- Classification of all NA users by risk level

---

## Usage Notes for Analysis

### For Claude Code
- This dataset is in event-level format (long format)
- Must aggregate to user-level for most analyses
- Event properties may be JSON strings requiring parsing
- Time-based features require date arithmetic
- Churn analysis should focus on users with `sale_confirmation_success`

### Recommended Analysis Order
1. Load and explore event types and distributions
2. Parse event properties into structured format
3. Aggregate to user-level features
4. Compare churned vs retained users (exclude NA initially)
5. Build predictive model on known churn status
6. Apply model to NA users
7. Generate insights and recommendations

---

## Appendix: Visual Reference

The PDF includes screenshots showing:
- **Onboarding Quiz Screens**: Goals, assistance type, interests selection
- **Feature Showcase Screens**: AI capabilities, value propositions, social proof
- **Paywall Screen**: Subscription options, pricing, features
- **Main Chat Interface**: Greeting, daily topics, message input
- **Chat Conversation Screen**: Messages, AI responses, model selector, feedback buttons
- **History Menu**: List of recent conversations with timestamps

These screenshots help understand the user journey and context for each event type.

---

**Document Version**: 1.0  
**Created**: December 2025  
**Purpose**: Comprehensive reference for churn analysis hackathon
