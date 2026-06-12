import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="Fitness Progress Dashboard",
    page_icon="💪",
    layout="wide"
)

# Sample Data
workouts_completed = 42
goal_workouts = 60
weight_lost = 18
calories_burned = 32500

# Sidebar Controls
st.sidebar.title("Dashboard Controls")

time_period = st.sidebar.selectbox(
    "Select Time Period",
    ["This Week", "This Month", "This Year"]
)

goal_multiplier = st.sidebar.slider(
    "Goal Difficulty",
    50, 150, 100
)

show_tips = st.sidebar.checkbox("Show Fitness Tips", value=True)

# Main Title
st.title("💪 Fitness Progress Dashboard")
st.write(f"Tracking progress for: **{time_period}**")

# Metrics Row
col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        label="Workouts Completed",
        value=workouts_completed,
        delta="+5"
    )

with col2:
    st.metric(
        label="Weight Lost (lbs)",
        value=weight_lost,
        delta="-2"
    )

with col3:
    st.metric(
        label="Calories Burned",
        value=f"{calories_burned:,}",
        delta="+1,800"
    )

# Tabs
tab1, tab2 = st.tabs(["Overview", "Details"])

with tab1:
    st.subheader("Goal Progress")

    adjusted_goal = int(goal_workouts * (goal_multiplier / 100))
    progress = workouts_completed / adjusted_goal

    st.progress(min(progress, 1.0))

    st.write(f"Current Goal: **{adjusted_goal} workouts**")
    st.write(f"Completed: **{workouts_completed} workouts**")

    if progress >= 1:
        st.success("🎉 Goal Achieved!")
    else:
        st.info(f"{adjusted_goal - workouts_completed} workouts remaining.")

with tab2:
    st.subheader("Detailed Statistics")

    st.write("### Weekly Activity")
    st.write("- Monday: Cardio")
    st.write("- Tuesday: Strength Training")
    st.write("- Wednesday: Rest Day")
    st.write("- Thursday: HIIT")
    st.write("- Friday: Upper Body")
    st.write("- Saturday: Running")
    st.write("- Sunday: Recovery")

    st.write("### Additional Stats")
    st.write(f"- Total Calories Burned: {calories_burned:,}")
    st.write(f"- Weight Lost: {weight_lost} lbs")
    st.write(f"- Workout Completion Rate: {round(progress * 100, 1)}%")

# Expander
with st.expander("📖 Fitness Tips & Notes"):
    st.write("""
    - Stay hydrated throughout the day.
    - Aim for 7–8 hours of sleep.
    - Focus on consistency rather than perfection.
    - Track progress weekly instead of daily.
    - Remember that recovery is part of training.
    """)

# Optional Content Controlled by Sidebar
if show_tips:
    st.success("💡 Tip of the Day: Small improvements every day lead to big results over time.")