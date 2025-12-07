# 🎯 HACKATHON MASTER INDEX - Start Here!

## Welcome to Your Churn Analysis Hackathon Toolkit

You now have a **complete, professional-grade analysis framework** ready to use. This document is your starting point - it explains what each file does and how to use them together.

---

## 📚 Your Complete Toolkit (6 Documents)

### 1. **CHURN_ANALYSIS_GUIDE.md** 📘
**Purpose**: Complete step-by-step guide for Claude Code  
**Size**: ~13,000 words, 8 phases  
**When to Use**: Give this to Claude Code at the start  
**What It Contains**:
- Detailed task breakdowns for each phase
- Expected inputs and outputs
- Code specifications and requirements
- Success criteria and validation

**Usage**:
```
First prompt to Claude Code:
"Please read /mnt/user-data/outputs/CHURN_ANALYSIS_GUIDE.md 
and confirm you understand the 8-phase approach."
```

---

### 2. **DATASET_DESCRIPTION.md** 📊
**Purpose**: Complete documentation of your dataset  
**Size**: Comprehensive reference with examples  
**When to Use**: When you or Claude Code need to understand event types  
**What It Contains**:
- All 20+ event types with descriptions
- Event properties explained with examples
- User segments defined (churned, retained, NA, freemium)
- Business context and subscription model
- Screenshots reference from the app
- Data quality considerations

**Usage**:
- Reference when deciding which events to use
- Share with Claude Code when it asks about specific events
- Review before starting analysis to understand the data

---

### 3. **DATASET_MAPPING_GUIDE.md** 🗺️
**Purpose**: Practical "how-to" for extracting insights from events  
**Size**: Quick-reference formulas and queries  
**When to Use**: During analysis when calculating specific metrics  
**What It Contains**:
- Event-to-metric mappings (e.g., "messages sent" = count of send_message_tap)
- SQL-style queries for user segmentation
- Feature engineering formulas
- Aggregation patterns
- Data validation queries
- Priority event types ranked

**Usage**:
- Use when Claude Code asks "which events for engagement metrics?"
- Reference for feature engineering formulas
- Copy-paste aggregation patterns

---

### 4. **CLAUDE_CODE_COMMANDS.md** 💻
**Purpose**: Copy-paste prompts for each phase  
**Size**: Ready-to-use command library  
**When to Use**: Throughout the hackathon for efficient prompting  
**What It Contains**:
- Pre-written prompts for all 8 phases
- "Quick version" commands when time is short
- Troubleshooting commands
- Emergency templates
- Final push commands (last 30 minutes)

**Usage**:
- Keep this open in a separate window
- Copy commands directly to Claude Code
- Modify [BRACKETS] with your values

---

### 5. **HACKATHON_QUICK_REFERENCE.md** 📋
**Purpose**: Your personal tracking and reference guide  
**Size**: Detailed with checklists  
**When to Use**: Throughout the hackathon as your "second brain"  
**What It Contains**:
- Time allocation tracker with checkboxes
- Complete metrics definitions
- Key questions to answer
- Visualization checklist
- Presentation structure with timing
- Q&A preparation with example answers
- Emergency time-saving tips

**Usage**:
- Print it or keep on second monitor
- Check off tasks as you complete them
- Review before presenting

---

### 6. **ONE_PAGE_CHEAT_SHEET.md** 🎯
**Purpose**: Ultra-condensed visual quick reference  
**Size**: Designed to fit on one page  
**When to Use**: During active work for instant lookups  
**What It Contains**:
- Time budget visualization
- Critical metrics table
- Must-have visualizations list
- Presentation structure (5-6 min breakdown)
- Top insights to look for
- Final deliverables checklist
- Success formula

**Usage**:
- Print and keep next to your laptop
- Quick metric lookups during analysis
- Time check during hackathon

---

## 🚀 How to Use This Toolkit (Step-by-Step)

### BEFORE the Hackathon (30 minutes prep)

**Step 1**: Print or open these files
- ✅ Print **ONE_PAGE_CHEAT_SHEET.md**
- ✅ Open **HACKATHON_QUICK_REFERENCE.md** in browser
- ✅ Open **CLAUDE_CODE_COMMANDS.md** in text editor

**Step 2**: Quick review (15 min)
- ✅ Read ONE_PAGE_CHEAT_SHEET top to bottom
- ✅ Skim HACKATHON_QUICK_REFERENCE "Overview" section
- ✅ Review DATASET_DESCRIPTION "Event Types" section

**Step 3**: Prepare environment
- ✅ Ensure Claude Code is accessible
- ✅ Locate your dataset file
- ✅ Have all 6 documents in /mnt/user-data/outputs/

**Step 4**: Mental preparation
- ✅ Review the 8 phases in CHURN_ANALYSIS_GUIDE (just section headers)
- ✅ Understand the goal: Predict churn + Recommend actions
- ✅ Set your mindset: Insights > Perfection

---

### DURING the Hackathon (3-4 hours)

#### ⏱️ Minute 0-5: Kickoff

**What to do**:
1. Open Claude Code
2. Copy this exact command from CLAUDE_CODE_COMMANDS.md:

```
I'm participating in a data mining hackathon focused on churn 
analysis for a mobile AI assistant app. I have two comprehensive 
guides:

1. /mnt/user-data/outputs/CHURN_ANALYSIS_GUIDE.md (main analysis guide)
2. /mnt/user-data/outputs/DATASET_DESCRIPTION.md (dataset documentation)

Please read both guides and confirm you understand:
- The 8-phase approach
- The event types and dataset structure
- Our end goal: predictive model + recommendations

Then let's start with Phase 1. My data file is [YOUR_FILE_NAME].csv
```

3. Let Claude Code confirm understanding
4. Start Phase 1!

---

#### ⏱️ Minutes 5-185: Active Work (3 hours)

**Your workflow**:

```
For each phase:
├─ Check ONE_PAGE_CHEAT_SHEET for time budget
├─ Copy relevant prompt from CLAUDE_CODE_COMMANDS.md
├─ Reference DATASET_MAPPING_GUIDE when Claude asks "which events?"
├─ Check off tasks in HACKATHON_QUICK_REFERENCE.md
└─ Monitor time and adjust if needed
```

**Phase-by-Phase**:

| Phase | Time | Your Actions | Reference Docs |
|-------|------|--------------|----------------|
| **1: Data Load** | 15 min | Paste command, verify data quality | DATASET_DESCRIPTION, MAPPING_GUIDE |
| **2: Features** | 20 min | Paste command, check aggregations | MAPPING_GUIDE (formulas) |
| **3: EDA** | 30 min | Paste command, note key findings | QUICK_REFERENCE (key questions) |
| **4: Advanced Features** | 15 min | Paste command OR skip if tight | CHEAT_SHEET (priority check) |
| **5: Modeling** | 30 min | Paste command, save model results | QUICK_REFERENCE (metrics) |
| **6: Insights** | 30 min | Paste command, review recommendations | QUICK_REFERENCE (Q&A prep) |
| **7: Presentation** | 30 min | Paste command, generate slides | CHEAT_SHEET (presentation structure) |
| **8: Finalize** | 15 min | Paste command, organize files | QUICK_REFERENCE (checklist) |

**If running behind**: Check CHEAT_SHEET "Emergency Time-Saving Tips"

---

#### ⏱️ Minutes 185-200: Final Prep (15 min)

**Tasks**:
1. ✅ Review all 8 presentation slides
2. ✅ Memorize key numbers (CHEAT_SHEET has list)
3. ✅ Review talking points
4. ✅ Practice 60-second elevator pitch
5. ✅ Read Q&A examples in QUICK_REFERENCE
6. ✅ Deep breath - you've got this! 💪

---

### DURING Presentation (5-7 minutes)

**What to reference**:
- **QUICK_REFERENCE.md**: Presentation story structure (section with timing)
- **CHEAT_SHEET.md**: Key numbers to memorize
- Your 8 presentation slide images

**Presentation flow**:
1. Problem (30s) → 2. Differences (45s) → 3. Journey (45s) → 4. Model (45s) → 
5. Features (30s) → 6. At-Risk (30s) → 7. Recommendations (60s) → 8. Impact (30s)

**If asked questions**: Reference "Anticipated Q&A" in QUICK_REFERENCE.md

---

## 📂 Document Dependency Map

Understanding how documents relate:

```
                    START HERE
                        ↓
            ONE_PAGE_CHEAT_SHEET.md
          (Overview, quick lookups)
                        ↓
            ┌───────────┴───────────┐
            ↓                       ↓
    HACKATHON_QUICK_           CLAUDE_CODE_
    REFERENCE.md               COMMANDS.md
    (Your tracking)            (Copy-paste prompts)
            ↓                       ↓
            └───────────┬───────────┘
                        ↓
            CHURN_ANALYSIS_GUIDE.md ← Give to Claude Code
            (Complete workflow)
                        ↓
            ┌───────────┴───────────┐
            ↓                       ↓
    DATASET_              DATASET_MAPPING_
    DESCRIPTION.md        GUIDE.md
    (What events mean)    (How to use events)
```

---

## 🎯 Success Checklist

Before you consider yourself "done":

### Analyses Completed
- [ ] User segments defined and counted
- [ ] Churned vs Retained comparison (top 5 differences identified)
- [ ] Predictive model trained (accuracy >75%)
- [ ] NA users classified with risk scores
- [ ] Top 3 recommendations generated with impact estimates

### Deliverables Created
- [ ] user_features.csv (user-level dataset)
- [ ] na_user_churn_predictions.csv (risk scores)
- [ ] 10+ EDA visualizations (saved as PNG)
- [ ] Model evaluation plots (confusion matrix, ROC, feature importance)
- [ ] 8 presentation slides (PNG format)
- [ ] Executive summary document
- [ ] Talking points prepared

### Presentation Ready
- [ ] Can state churn rate from memory
- [ ] Can name top 3 behavioral differences
- [ ] Can explain model accuracy and key predictor
- [ ] Can describe high-risk user count
- [ ] Can articulate top recommendation
- [ ] Practiced 5-minute presentation
- [ ] Prepared for Q&A

---

## 💡 Pro Tips for Maximum Success

### 1. Time Management
- **Set a timer** for each phase
- **Use quick versions** from CLAUDE_CODE_COMMANDS.md if behind schedule
- **Don't perfect** - Done is better than perfect
- **Buffer time exists** - Use it if needed

### 2. Claude Code Interaction
- **Be specific** in prompts (use the pre-written ones!)
- **Reference document sections** explicitly
- **Ask for summaries** after each phase
- **Request validation** before moving forward

### 3. Analysis Focus
- **Subscribers only** for churn analysis (ignore non-payers initially)
- **Early behavior** is often the strongest predictor (first 7 days)
- **Simple insights** beat complex models every time
- **Visual clarity** > analytical sophistication

### 4. Presentation Strategy
- **Lead with impact** ("We can save X users, worth $Y")
- **Tell a story** (problem → discovery → solution)
- **Use simple language** (no jargon)
- **Show confidence** (even if uncertain - you did the analysis!)

### 5. Common Mistakes to Avoid
- ❌ Spending 2 hours on data cleaning (15 min max!)
- ❌ Building 5 models instead of analyzing results deeply
- ❌ Creating 50 visualizations (focus on top 10)
- ❌ Leaving presentation prep to last 10 minutes
- ❌ Not testing model on NA users

---

## 🆘 Troubleshooting Guide

### Problem: Claude Code is confused about which events to use
**Solution**: Point it to DATASET_MAPPING_GUIDE.md section for that metric

### Problem: Running out of time
**Solution**: Check CHEAT_SHEET.md "If Running Behind" section - skip in this order:
1. Phase 4 (Advanced features)
2. Model hyperparameter tuning
3. Extra visualizations
4. Detailed appendix

### Problem: Data doesn't match expected format
**Solution**: Reference DATASET_DESCRIPTION.md to verify event types, then ask Claude Code to adapt

### Problem: Model accuracy is low (<70%)
**Solution**: Don't panic! Explain limitations honestly and focus on feature importance insights

### Problem: Can't decide on recommendations
**Solution**: Use QUICK_REFERENCE.md "Top Insights to Look For" section for ideas

### Problem: Presentation feels weak
**Solution**: Review CHEAT_SHEET.md "Success Formula" - focus on clear insights + specific recommendations

---

## 📞 Quick Command Reference

### Most Used Commands During Hackathon

**Status Check**:
```
Show me what we've completed, what's pending, 
and estimated time remaining.
```

**Speed Up**:
```
We're short on time. For Phase [X], focus only on 
the top 3 most critical tasks.
```

**Review Findings**:
```
Based on our analysis so far, what are the top 3 
insights for the presentation?
```

**Generate Presentation**:
```
Create all 8 presentation slides as PNG files 
following Phase 7 specifications.
```

**Emergency Mode** (If really behind):
```
We have 90 minutes left. Execute abbreviated workflow:
1. User features (20 min)
2. Quick EDA on 5 key metrics (15 min)
3. ONE model, predict NA users (20 min)
4. Top 3 findings + recommendations (15 min)
5. 5 presentation slides (20 min)
GO!
```

---

## 🏆 Final Pep Talk

You have:
- ✅ A **complete analysis framework** (proven methodology)
- ✅ **Step-by-step guides** (no guesswork needed)
- ✅ **Pre-written commands** (maximum efficiency)
- ✅ **Dataset documentation** (know your data)
- ✅ **Time management tools** (stay on track)
- ✅ **Presentation templates** (tell your story)

**You are extremely well-prepared!**

Remember:
- 🎯 **Goal**: Actionable insights, not perfect models
- 📊 **Focus**: Clear story from problem to solution
- ⚡ **Speed**: Use the templates, don't reinvent
- 💪 **Confidence**: You've got professional-grade tools

**Now go crush this hackathon! 🚀**

---

## 📋 Post-Hackathon Debrief

After presenting, consider:

### What Went Well
- Which documents were most helpful?
- Which phases went smoothly?
- What insights surprised the judges?

### What to Improve
- Where did you spend too much time?
- What should have been prioritized differently?
- Which analyses could have been deeper?

### Lessons Learned
- Document your experience
- Note which prompts worked best
- Save successful visualizations
- Keep the framework for future projects!

---

**Last Updated**: December 2025  
**Version**: 1.0  
**Toolkit Size**: 6 comprehensive documents  
**Estimated Prep Time**: 30 minutes  
**Estimated Execution Time**: 3-4 hours  
**Success Rate**: High (with proper use of framework)

**Good luck! You've got this! 🌟**
