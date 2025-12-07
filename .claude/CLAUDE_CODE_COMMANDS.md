# Claude Code Command Sheet - Churn Analysis Hackathon

## How to Use This Guide

Copy and paste these commands directly to Claude Code to move through the analysis efficiently. Replace [BRACKETS] with your actual values.

---

## GETTING STARTED

### Initial Setup
```
I'm participating in a data mining hackathon focused on churn analysis 
for a mobile AI assistant app. I have a comprehensive guide at 
/mnt/user-data/outputs/CHURN_ANALYSIS_GUIDE.md

Please read this guide and confirm you understand the overall approach 
and the 8 phases we'll be working through.
```

### Load Your Data
```
The dataset is located at [YOUR_FILE_PATH]/[YOUR_FILE_NAME].csv

Let's start with Phase 1 of the guide. Please:
1. Load and inspect the data
2. Show me the structure, event types, and data quality
3. Identify unique users and date range
4. Check for any obvious issues

Create a summary of what we're working with.
```

---

## PHASE 1: DATA EXPLORATION

### Basic Exploration
```
Following Phase 1, Task 1.1-1.4 from the guide:
- Display first 10 rows
- Show all event types and their counts
- Check for missing values
- Show user segments breakdown (churn_status distribution)
- Create basic visualizations (event distribution, user segments)

Save outputs to appropriate files.
```

---

## PHASE 2: USER FEATURE ENGINEERING

### Create User-Level Dataset
```
Now let's move to Phase 2. Create a comprehensive user-level dataset 
following Tasks 2.1-2.7 from the guide.

For each user, calculate ALL the metrics listed:
- Engagement metrics (messages, days active, sessions, etc.)
- Onboarding metrics (completion, time, etc.)
- Conversion metrics (subscription, paywall, etc.)
- Feature usage (advanced model, history, feedback, errors)
- Churn metrics (status, days to churn, recency)
- Early behavior (first 7 days activity)

Save as 'user_features.csv' and show me summary statistics.
```

### Quick Feature Check
```
Show me:
1. The first 10 rows of user_features
2. Summary statistics for key metrics
3. Distribution of churn_status
4. Any missing values that need attention
```

---

## PHASE 3: EXPLORATORY DATA ANALYSIS

### Full EDA Suite
```
Following Phase 3 of the guide, perform comprehensive EDA:

Tasks 3.1-3.2: Statistical comparison of churned vs retained users
- Create comparison table with means, medians, differences
- Perform statistical tests (t-tests)
- Identify statistically significant differences

Tasks 3.3-3.9: Create all visualizations comparing churned vs retained:
- Engagement comparison plots
- Onboarding analysis
- Feature adoption charts
- Conversion patterns
- Error analysis
- Early behavior comparison
- Temporal/recency analysis

Task 3.10: Create summary of top differentiators
- Rank features by difference magnitude
- Show top 15 with statistics

Save all plots to 'eda_plots/' folder.
```

### Quick EDA Version (If Short on Time)
```
We're short on time. Focus on the TOP 5 most impactful analyses from Phase 3:

1. Create engagement comparison box plots (messages, days_active, sessions)
2. Onboarding completion rate by churn status
3. Early behavior analysis (first 7 days)
4. Feature adoption comparison (advanced model, history)
5. Top 10 differentiators summary table

Make the visualizations presentation-ready and save them.
```

### Review EDA Results
```
Based on the EDA we just completed:
1. What are the top 3 behavioral differences between churned and retained users?
2. Which metrics show the strongest correlation with churn?
3. Are there any surprising findings?
4. What are the key insights for our presentation?

Summarize in bullet points.
```

---

## PHASE 4: ADVANCED FEATURE ENGINEERING

### Create Enhanced Features
```
Following Phase 4, engineer additional features:
- Ratio and derived features (engagement ratios, quality interactions)
- Categorical binning (engagement levels, activity levels)
- Behavioral flags (power_user, quick_engager, at_risk, etc.)
- Composite scores (engagement_score, onboarding_quality_score, activation_score)

Add to user_features and save as 'user_features_engineered.csv'
Show correlation matrix for new features vs churn.
```

### Skip Phase 4 (If Time-Constrained)
```
We're skipping Phase 4 advanced feature engineering for now.
Let's proceed to modeling with the existing features from Phase 2.
```

---

## PHASE 5: PREDICTIVE MODELING

### Full Modeling Pipeline
```
Following Phase 5, build predictive models:

Task 5.1: Prepare data for modeling
- Filter to churned and retained users only
- Create target variable (y = churned)
- Train-test split (70-30, stratified)
- Handle missing values
- Scale features

Tasks 5.2-5.3: Train both models
- Logistic Regression (baseline, interpretable)
- Random Forest (advanced performance)

For each model:
- Calculate all metrics (accuracy, precision, recall, F1, ROC-AUC)
- Create confusion matrix
- Show feature importance
- Generate classification report

Task 5.4: Compare models side-by-side

Task 5.6: Predict NA users
- Apply best model to users with churn_status == 'NA'
- Create risk segments (high/medium/low)
- Save predictions to 'na_user_churn_predictions.csv'

Create all visualizations specified in the guide.
```

### Quick Modeling Version
```
We need to move fast. Build ONE model (Random Forest) following these steps:

1. Prepare data: filter to churned/retained, create target, train-test split
2. Train Random Forest with default good parameters
3. Evaluate: show accuracy, precision, recall, F1, ROC-AUC
4. Feature importance: show top 15 features
5. Predict NA users and categorize by risk level

Create essential visualizations:
- Confusion matrix
- ROC curve  
- Feature importance bar chart
- NA user risk distribution

Save predictions to 'na_user_churn_predictions.csv'
```

### Review Model Results
```
Based on the modeling results:
1. What's our model accuracy and key performance metrics?
2. What are the top 5 features predicting churn?
3. How many NA users are high-risk?
4. What do the feature importances tell us about user behavior?

Provide a clear summary for the presentation.
```

---

## PHASE 6: BUSINESS INSIGHTS

### Generate Insights and Recommendations
```
Following Phase 6, translate our findings into business insights:

Task 6.1: Key findings summary
- Top 5 behavioral differences
- Critical moments in user journey
- Churn risk factors from model
- Protective factors (retention signals)

Task 6.2: Actionable recommendations
Create specific recommendations for:
- Onboarding optimization
- Early engagement strategies
- Feature adoption improvements
- Error reduction
- Re-engagement tactics
- Subscription strategy
- Predictive intervention

For each recommendation include:
- Problem statement
- Specific action
- Expected impact
- Implementation difficulty
- Priority level

Task 6.3: Estimate impact
- Calculate potential churn reduction
- Estimate users saved
- Show conservative, moderate, optimistic scenarios

Task 6.4: User segmentation strategy
Define segments and actions for:
- Champions (low risk, high engagement)
- At-risk power users
- Struggling users
- Trial optimizers
- Dormant users

Save all outputs as specified in the guide.
```

### Express Insights Version
```
Create a concise insights package:

1. Top 3 behavioral differences with numbers
2. Top 3 recommendations with expected impact
3. High-risk user count and characteristics
4. One-paragraph executive summary

Make it presentation-ready.
```

---

## PHASE 7: PRESENTATION MATERIALS

### Create Full Presentation
```
Following Phase 7, create presentation materials:

Task 7.2: Generate all 8 presentation slides as high-quality PNG images:
1. The problem (churn rate, users at risk)
2. Behavioral differences (top 5 comparison)
3. User journey with critical moments
4. Model performance summary
5. Feature importance (top 10)
6. At-risk users breakdown
7. Top 3 recommendations
8. Expected impact scenarios

Use clean design, large fonts, minimal text, consistent colors.
Make them immediately presentation-ready.

Task 7.1: Create executive summary (1 page)
Task 7.3: Create talking points for each slide

Save everything to 'presentation/' folder.
```

### Quick Presentation Version
```
We need presentation materials NOW. Create:

1. 5 ESSENTIAL slides (PNG format):
   - The Problem (churn rate, why it matters)
   - Key Findings (top 3 behavioral differences)
   - Model Results (accuracy, feature importance)
   - At-Risk Users (high-risk count and characteristics)
   - Top 3 Recommendations (with expected impact)

2. One-page executive summary

3. Bullet-point talking points (30 seconds per slide)

Make visuals clear and professional.
```

---

## PHASE 8: FINAL ASSEMBLY

### Organize Everything
```
Following Phase 8, organize all outputs:

1. Create folder structure:
   - 1_data/
   - 2_analysis/
   - 3_models/
   - 4_insights/
   - 5_presentation/

2. Move all files to appropriate folders
3. Create README.txt explaining structure
4. Create START_HERE.txt as quick guide
5. Generate completion checklist

Provide me with a summary of all deliverables.
```

---

## TROUBLESHOOTING COMMANDS

### Check Progress
```
Show me a status report:
- Which phases we've completed
- What files have been created
- What's pending
- Estimated time remaining
```

### Resume After Break
```
I'm back. Remind me:
- What phase we were on
- What we've completed so far
- What are the next critical tasks
- Any key findings we've discovered
```

### Fix Issues
```
I'm seeing an error with [DESCRIBE ERROR]. 
The issue appears in [PHASE/TASK].
Can you debug and provide a solution?
```

### Skip Non-Essential
```
We're running out of time. What can we skip from [PHASE X] 
without compromising the final presentation?
Focus on the minimum viable deliverables.
```

---

## FINAL PUSH COMMANDS

### 30 Minutes Before Presentation
```
We have 30 minutes left. Priority order:

1. Ensure we have answers to these key questions:
   - What's the churn rate?
   - What are the top 3 behavioral differences?
   - What's our model accuracy?
   - How many high-risk users?
   - What are our top 3 recommendations?

2. Make sure we have these files:
   - 5 essential presentation slides (PNG)
   - Executive summary
   - Key findings document
   - NA user predictions with risk scores

3. Practice presentation: generate talking points (30 sec per slide)

Focus only on what's needed to present confidently.
```

### Generate Presentation Script
```
Based on everything we've done, create a 5-minute presentation script 
following this structure:

Slide 1 (30 sec): Problem - churn rate and impact
Slide 2 (45 sec): Behavioral differences we found
Slide 3 (45 sec): Model performance and predictions
Slide 4 (30 sec): At-risk users
Slide 5 (60 sec): Top 3 recommendations
Closing (30 sec): Expected impact and next steps

Include key numbers and smooth transitions.
```

### Last-Minute Prep
```
Final checklist before presenting:
1. List all key numbers I need to memorize
2. Top 3 insights to emphasize
3. Most likely questions and answers
4. Strongest visualization to highlight
5. One-sentence elevator pitch for our findings
```

---

## POST-PRESENTATION

### Generate Documentation
```
The presentation is done. Now create comprehensive documentation:
1. Detailed methodology document
2. Complete findings report
3. Technical appendix
4. Code documentation
5. Future analysis suggestions

Save everything in organized format.
```

---

## TIPS FOR EFFECTIVE PROMPTING

✅ **DO:**
- Reference specific phase and task numbers from the guide
- Ask for outputs to be saved with clear filenames
- Request summaries after completing major tasks
- Ask for presentation-ready visualizations explicitly
- Specify when you need a "quick version" due to time constraints

❌ **DON'T:**
- Ask vague questions like "analyze the data"
- Forget to specify output format (CSV, PNG, etc.)
- Skip data validation steps
- Assume previous context - always reference what phase you're on

---

## EMERGENCY TEMPLATES

### All-in-One Express Command (If Extremely Short on Time)
```
EMERGENCY MODE: We have 90 minutes total.

Execute this abbreviated workflow:

1. Load data and create user_features (20 min)
2. Quick EDA: Compare churned vs retained on 5 key metrics (15 min)
3. Train ONE model (Random Forest), predict NA users (20 min)
4. Generate top 3 findings and top 3 recommendations (15 min)
5. Create 5 presentation slides (20 min)

Focus on deliverables over perfection. GO!
```

---

Good luck with your hackathon! 🚀
