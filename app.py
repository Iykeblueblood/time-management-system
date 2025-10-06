import streamlit as st

# --- CORPUS OF RECOMMENDATIONS ---
# This dictionary holds additional, more detailed recommendations categorized by time management areas.
corpus = {
    "PLANNING": [
        "**Recommendation:** Use the 'Eat the Frog' method: tackle your most challenging and important task first thing in the morning to build momentum.",
        "**Recommendation:** Create a 'Master List' of all your tasks and then pull a small number of tasks for your 'Daily List' to stay focused."
    ],
    "PRIORITIZATION": [
        "**Recommendation:** Try the MoSCoW method (Must have, Should have, Could have, Won't have) to categorize your tasks and allocate your effort effectively.",
        "**Recommendation:** Use the 1-3-5 rule: On any given day, assume you can accomplish 1 big thing, 3 medium things, and 5 small things."
    ],
    "PROCRASTINATION": [
        "**Recommendation:** Break a task into the smallest possible first step. Instead of 'write report,' start with 'open document and write the title'. This makes it easier to start.",
        "**Recommendation:** Find an accountability partner. Share your daily goals with them to create external motivation."
    ],
    "FOCUS": [
        "**Recommendation:** Use noise-cancelling headphones or play ambient sounds to minimize auditory distractions and signal to others that you are in deep work.",
        "**Recommendation:** Set specific 'email and social media check' times in your calendar rather than reacting to every notification."
    ],
    "SCHEDULING": [
        "**Recommendation:** Always block out 'buffer time' between meetings and appointments to account for travel, preparation, or unexpected delays.",
        "**Recommendation:** Try 'Timeboxing' your tasks. Instead of just working on a task until it's done, allocate a fixed time period (e.g., 60 minutes) to it in your calendar."
    ],
    "HABITS": [
        "**Recommendation:** Try 'habit stacking'. Link a new desired habit with an existing one. For example, 'After I finish my morning coffee, I will plan my day for 5 minutes'.",
        "**Recommendation:** Follow the '2-Minute Rule'. If a task takes less than two minutes to complete, do it immediately instead of postponing it."
    ]
}

# --- EXPERT SYSTEM ENGINE ---
def get_time_management_advice(user_inputs):
    """
    This function acts as the rule-based expert system.
    It takes user inputs, applies a set of 20 rules, and returns personalized advice.
    """
    rules_fired = []
    recommendation_categories = set()

    # --- RULE SET (20 RULES) ---

    # Category: Planning & Prioritization
    if user_inputs["planning_frequency"] in ["Rarely", "Never"]:
        rules_fired.append("Rule 1: You don't plan consistently. **Suggestion:** Start each day by listing your top 3 priorities to provide clear direction.")
        recommendation_categories.add("PLANNING")

    if user_inputs["goal_clarity"] == "Not very clear":
        rules_fired.append("Rule 2: Your goals are not clear. **Suggestion:** Define your goals using the SMART (Specific, Measurable, Achievable, Relevant, Time-bound) framework.")
        recommendation_categories.add("PLANNING")

    if user_inputs["prioritization_method"] == "I react to whatever comes up":
        rules_fired.append("Rule 3: You lack a formal prioritization system. **Suggestion:** Use a method like the Eisenhower Matrix to decide what is Urgent, Important, both, or neither.")
        recommendation_categories.add("PRIORITIZATION")

    if user_inputs["task_breakdown"] == "No, I tackle them whole" and user_inputs["feeling_overwhelmed"] == "Often":
        rules_fired.append("Rule 4: You feel overwhelmed by large tasks. **Suggestion:** Break down large projects into smaller, more manageable sub-tasks to reduce overwhelm and make starting easier.")
        recommendation_categories.add("PROCRASTINATION")

    if user_inputs["work_style"] == "Mostly reactive to requests":
        rules_fired.append("Rule 5: Your work style is more reactive than proactive. **Suggestion:** Block out 'proactive time' in your calendar for your most important work.")
        recommendation_categories.add("SCHEDULING")

    # Category: Procrastination & Focus
    if user_inputs["procrastination_frequency"] == "Often":
        rules_fired.append("Rule 6: You procrastinate frequently. **Suggestion:** Try the Pomodoro Technique. Work in focused 25-minute intervals with short breaks in between.")
        recommendation_categories.add("PROCRASTINATION")

    if "Social media notifications" in user_inputs["common_distractions"] or "Email pop-ups" in user_inputs["common_distractions"]:
        rules_fired.append("Rule 7: You are easily distracted by notifications. **Suggestion:** Turn off all non-essential notifications on your phone and computer during work periods.")
        recommendation_categories.add("FOCUS")

    if user_inputs["multitasking_frequency"] == "Constantly":
        rules_fired.append("Rule 8: You multitask frequently. **Suggestion:** Focus on one task at a time (single-tasking). This improves the quality of your work and can actually be faster.")
        recommendation_categories.add("FOCUS")

    if user_inputs["energy_levels"] == "Low in the morning, high in the afternoon":
        rules_fired.append("Rule 9: Your energy levels fluctuate. **Suggestion:** Schedule your most demanding tasks during your peak energy periods (in your case, the afternoon).")
        recommendation_categories.add("PLANNING")

    if user_inputs["perfectionism_tendency"] == "Yes, it slows me down":
        rules_fired.append("Rule 10: Perfectionism may be causing delays. **Suggestion:** Focus on 'done is better than perfect.' Set a time limit for tasks to prevent over-working them.")
        recommendation_categories.add("PROCRASTINATION")

    # Category: Scheduling & Time Blocking
    if user_inputs["calendar_usage"] in ["Rarely", "Never"]:
        rules_fired.append("Rule 11: You are not using a calendar effectively. **Suggestion:** Start using a digital or physical calendar to schedule all commitments, including personal ones.")
        recommendation_categories.add("SCHEDULING")

    if user_inputs["time_estimation_accuracy"] == "I'm usually wrong":
        rules_fired.append("Rule 12: You struggle with estimating how long tasks will take. **Suggestion:** For one week, track the time you spend on different tasks to get a more realistic baseline.")
        recommendation_categories.add("PLANNING")

    if user_inputs["break_frequency"] == "I work for hours without a break":
        rules_fired.append("Rule 13: You are not taking enough breaks. **Suggestion:** Schedule short, regular breaks (e.g., 5 minutes every hour) to rest and maintain high energy levels.")
        recommendation_categories.add("HABITS")

    if user_inputs["meeting_overload"] == "Yes, I have too many":
        rules_fired.append("Rule 14: You feel overloaded with meetings. **Suggestion:** Politely decline meetings that don't have a clear agenda or purpose. Suggest handling the topic via email instead.")
        recommendation_categories.add("SCHEDULING")

    if user_inputs["personal_time_scheduling"] == "No, it just happens if there's time":
        rules_fired.append("Rule 15: You don't schedule personal time. **Suggestion:** Treat personal time and hobbies as important appointments. Block them out in your calendar to ensure they happen.")
        recommendation_categories.add("HABITS")

    # Category: Habits & Environment
    if user_inputs["daily_routine_consistency"] == "Very inconsistent":
        rules_fired.append("Rule 16: Your daily routine is inconsistent. **Suggestion:** Establish a simple morning and evening routine to bookend your day and create structure.")
        recommendation_categories.add("HABITS")

    if user_inputs["workspace_organization"] == "Cluttered and disorganized":
        rules_fired.append("Rule 17: Your workspace is cluttered. **Suggestion:** A tidy workspace can lead to a clearer mind. Take 5 minutes at the end of each day to organize your desk.")
        recommendation_categories.add("HABITS")

    if user_inputs["sleep_quality"] == "Poor":
        rules_fired.append("Rule 18: Your sleep quality is poor. **Suggestion:** Good time management starts with good rest. Improve sleep hygiene by setting a regular bedtime and avoiding screens 30 minutes before bed.")
        recommendation_categories.add("HABITS")

    if user_inputs["difficulty_saying_no"] == "Yes, I agree to too many things":
        rules_fired.append("Rule 19: You have difficulty saying 'no'. **Suggestion:** Protecting your time is crucial. Practice politely declining requests that don't align with your main priorities.")
        recommendation_categories.add("PRIORITIZATION")

    if user_inputs["review_frequency"] == "Never":
        rules_fired.append("Rule 20: You don't review your progress. **Suggestion:** Conduct a weekly review every Friday to assess what went well, what didn't, and what to adjust for the next week.")
        recommendation_categories.add("PLANNING")
    
    return rules_fired, list(recommendation_categories)


# --- STREAMLIT USER INTERFACE ---
st.set_page_config(layout="wide")

st.title("🤖 Hybrid Expert System for Time Management Coaching")
st.markdown("Answer the questions below to receive a personalized coaching report based on your habits and challenges. The system uses a set of 20 rules and a knowledge base to generate advice.")

st.markdown("---")

# All inputs are on the main screen
st.header("Tell Us About Your Habits")

# Use columns for a better layout
col1, col2 = st.columns(2)

with col1:
    st.subheader("Planning and Prioritization")
    planning_frequency = st.selectbox(
        "How often do you plan your day or week?",
        ["Daily", "A few times a week", "Rarely", "Never"]
    )
    goal_clarity = st.radio(
        "How clear are your long-term goals?",
        ["Very clear", "Somewhat clear", "Not very clear"]
    )
    prioritization_method = st.selectbox(
        "How do you prioritize tasks?",
        ["Using a system (e.g., Eisenhower Matrix)", "I make a simple to-do list", "I react to whatever comes up", "I don't prioritize"]
    )
    task_breakdown = st.radio(
        "Do you break large tasks into smaller steps?",
        ["Yes, always", "Sometimes", "No, I tackle them whole"]
    )
    work_style = st.radio(
        "Is your work style...",
        ["Mostly proactive and planned", "A mix of proactive and reactive", "Mostly reactive to requests"]
    )
    time_estimation_accuracy = st.radio(
        "How accurate are your time estimations for tasks?",
        ["Usually accurate", "It's a 50/50 guess", "I'm usually wrong"]
    )

with col2:
    st.subheader("Focus and Procrastination")
    procrastination_frequency = st.selectbox(
        "How often do you find yourself procrastinating on important tasks?",
        ["Rarely", "Sometimes", "Often"]
    )
    common_distractions = st.multiselect(
        "What are your most common distractions? (Select all that apply)",
        ["Social media notifications", "Email pop-ups", "Colleagues interrupting", "Noise in my environment", "Personal thoughts"]
    )
    multitasking_frequency = st.radio(
        "How often do you multitask?",
        ["Rarely, I focus on one thing", "Sometimes", "Constantly"]
    )
    energy_levels = st.selectbox(
        "When is your mental energy typically at its peak?",
        ["High in the morning", "High in the afternoon", "Even throughout the day", "Low in the morning, high in the afternoon"]
    )
    perfectionism_tendency = st.radio(
        "Does perfectionism ever slow you down?",
        ["No, not really", "Yes, it slows me down"]
    )
    feeling_overwhelmed = st.radio(
        "How often do you feel overwhelmed by your workload?",
        ["Rarely", "Sometimes", "Often"]
    )


st.markdown("---")
# Second row of columns
col3, col4 = st.columns(2)

with col3:
    st.subheader("Scheduling and Environment")
    calendar_usage = st.selectbox(
        "How do you use a calendar?",
        ["For all appointments and tasks", "Only for important meetings", "Rarely", "Never"]
    )
    break_frequency = st.radio(
        "How often do you take breaks during work?",
        ["Every hour or so", "A few times a day", "I work for hours without a break"]
    )
    meeting_overload = st.radio(
        "Do you feel you have too many meetings?",
        ["No, it's manageable", "Yes, I have too many"]
    )
    workspace_organization = st.radio(
        "How would you describe your primary workspace?",
        ["Clean and organized", "A bit messy", "Cluttered and disorganized"]
    )

with col4:
    st.subheader("Habits and Review")
    personal_time_scheduling = st.radio(
        "Do you schedule personal time (hobbies, relaxation)?",
        ["Yes, it's in my calendar", "No, it just happens if there's time"]
    )
    daily_routine_consistency = st.selectbox(
        "How consistent is your daily routine (e.g., wake-up time)?",
        ["Very consistent", "Somewhat consistent", "Very inconsistent"]
    )
    sleep_quality = st.radio(
        "How would you rate your typical sleep quality?",
        ["Good", "Average", "Poor"]
    )
    difficulty_saying_no = st.radio(
        "Do you find it difficult to say 'no' to new requests?",
        ["No, I can protect my time", "Yes, I agree to too many things"]
    )
    review_frequency = st.selectbox(
        "How often do you review your progress and adjust your plans?",
        ["Weekly", "Monthly", "Rarely", "Never"]
    )


st.markdown("---")

# The button to trigger the expert system
if st.button("🚀 Get My Personalized Coaching Report", use_container_width=True):
    # Collect all inputs into a dictionary
    user_inputs = {
        "planning_frequency": planning_frequency,
        "goal_clarity": goal_clarity,
        "prioritization_method": prioritization_method,
        "task_breakdown": task_breakdown,
        "work_style": work_style,
        "procrastination_frequency": procrastination_frequency,
        "common_distractions": common_distractions,
        "multitasking_frequency": multitasking_frequency,
        "energy_levels": energy_levels,
        "perfectionism_tendency": perfectionism_tendency,
        "calendar_usage": calendar_usage,
        "time_estimation_accuracy": time_estimation_accuracy,
        "break_frequency": break_frequency,
        "meeting_overload": meeting_overload,
        "personal_time_scheduling": personal_time_scheduling,
        "daily_routine_consistency": daily_routine_consistency,
        "workspace_organization": workspace_organization,
        "sleep_quality": sleep_quality,
        "difficulty_saying_no": difficulty_saying_no,
        "review_frequency": review_frequency,
        "feeling_overwhelmed": feeling_overwhelmed
    }

    # Get advice from the expert system
    fired_rules, rec_categories = get_time_management_advice(user_inputs)

    st.markdown("---")
    st.header("Your Personalized Coaching Report")

    if not fired_rules:
        st.success("Great job! Based on your answers, your time management habits seem very strong. Keep up the excellent work!")
    else:
        # --- Display Rule-Based Advice ---
        st.subheader("📋 Direct Advice Based on Your Answers")
        st.info("This advice comes directly from the rule-based expert system based on your specific challenges.")
        for advice in fired_rules:
            st.markdown(f"- {advice}")

        # --- Display Corpus-Based Recommendations ---
        if rec_categories:
            st.subheader("\n💡 Deeper Recommendations from the Knowledge Base")
            st.warning("Here are some additional, actionable techniques from our corpus to help you in the areas identified above.")
            for category in rec_categories:
                st.markdown(f"#### For: {category.title()}")
                for recommendation in corpus[category]:
                    st.markdown(f"- {recommendation}")