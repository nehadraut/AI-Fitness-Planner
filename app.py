import streamlit as st

from crew import generate_fitness_plan
from tasks import fitness_analysis_task, workout_plan_task, diet_plan_task, motivation_task

# Page configuration
st.set_page_config(page_title="AI Fitness Planner", page_icon="💪", layout="wide")

# Coloured banner
st.markdown("""
<div style="background:linear-gradient(90deg,#ff512f,#dd2476);padding:28px;border-radius:16px;color:white">
<h1 style="color:white;margin:0">💪 AI Fitness Planner</h1>
<p style="margin:0">Four AI coaches, one personal plan</p>
</div>
""", unsafe_allow_html=True)
st.caption("General guidance only, not medical advice.")

# Sidebar form
with st.sidebar:
    st.header("🏃 Your Information")
    with st.form("fitness_form"):
        name = st.text_input("Your Name")
        age = st.number_input("Age", 18, 90, 25)
        height = st.number_input("Height (cm)", 120, 220, 170)
        weight = st.number_input("Weight (kg)", 35, 200, 70)
        goal = st.selectbox("Goal", ["General Fitness", "Build Muscle", "Lose Fat", "Improve Stamina"])
        experience = st.selectbox("Experience Level", ["Beginner", "Intermediate", "Advanced"])
        place = st.radio("Workout Place", ["Home", "Gym"], horizontal=True)
        food = st.selectbox("Food Preference", ["Vegetarian", "Non-vegetarian", "Vegan", "Eggetarian"])
        health = st.text_area("Injuries or Health Conditions", placeholder="Example: Knee pain, or None")
        submitted = st.form_submit_button("🚀 Generate Plan", type="primary", use_container_width=True)

# Summary cards
bmi = weight / (height / 100) ** 2
col1, col2, col3 = st.columns(3)
col1.metric("BMI", f"{bmi:.1f}")
col2.metric("Goal", goal)
col3.metric("Level", experience)
st.caption("BMI is only a rough screening number. It does not measure muscle or overall health.")

# Generate and remember the plan
if submitted:
    user_data = {
        "age": age, "height": height, "weight": weight, "goal": goal,
        "experience": experience, "place": place, "food": food,
        "health": health or "None"
    }
    try:
        with st.spinner("Your four AI coaches are working together..."):
            full_plan = generate_fitness_plan(user_data)

        st.session_state.full_plan = full_plan
        st.session_state.parts = [
            task.output.raw for task in
            (fitness_analysis_task, workout_plan_task, diet_plan_task, motivation_task)
        ]
        st.balloons()
    except Exception as e:
        st.error("Something went wrong while generating your plan.")
        st.exception(e)

# Show the plan in tabs
if "parts" in st.session_state:
    st.success(f"Your plan is ready{', ' + name if name else ''}!")
    tabs = st.tabs(["📊 Analysis", "🏋️ Workout", "🥗 Diet", "🔥 Motivation"])
    for tab, text in zip(tabs, st.session_state.parts):
        with tab:
            st.markdown(text)

    st.download_button("⬇️ Download Plan", st.session_state.full_plan, "fitness_plan.txt")

    # Weekly tracker (resets if you refresh the page)
    st.subheader("✅ Weekly Tracker")
    days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    done = sum(col.checkbox(day) for col, day in zip(st.columns(7), days))
    st.progress(done / 7, text=f"{done} of 7 days completed (rest days count too)")
else:
    st.info("👈 Fill in your details in the sidebar and click Generate Plan.")