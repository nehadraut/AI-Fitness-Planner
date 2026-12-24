from crewai import Task

PROFILE = """
User Information:
Age: {age}
Height: {height} cm
Weight: {weight} kg
Goal: {goal}
Experience Level: {experience}
Workout Place: {place}
Food Preference: {food}
Injuries or Health Conditions: {health}
"""

# TASK 1: FITNESS ANALYSIS
fitness_analysis_task = Task(
    description="Analyze this user's fitness profile. Be honest and realistic. "
                "Say when they should see a doctor first." + PROFILE,
    expected_output="A short report: profile, strengths, limits, safety notes, realistic goals.",
    agent=None
)

# TASK 2: WORKOUT PLAN
workout_plan_task = Task(
    description="Create a 7-day workout plan with rest days, warm-up and cool-down. "
                "Respect all injuries and health conditions." + PROFILE,
    expected_output="A day-by-day plan with exercises, sets, reps and rest.",
    agent=None,
    context=[fitness_analysis_task]
)

# TASK 3: DIET PLAN
diet_plan_task = Task(
    description="Suggest balanced meals that match the food preference and workouts. "
                "No crash diets." + PROFILE,
    expected_output="A simple meal guide: breakfast, lunch, snack, dinner and water.",
    agent=None,
    context=[fitness_analysis_task, workout_plan_task]
)

# TASK 4: MOTIVATION AND TRACKING
motivation_task = Task(
    description="Give habit tips and a simple weekly way to track progress." + PROFILE,
    expected_output="Motivation tips, a weekly checklist and signs to stop and rest.",
    agent=None,
    context=[fitness_analysis_task, workout_plan_task, diet_plan_task]
)

print("All four AI tasks created successfully!")