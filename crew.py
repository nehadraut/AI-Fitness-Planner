from crewai import Crew, Process

# Import our four agents
from agents import (
    fitness_analyzer,
    workout_planner,
    nutrition_coach,
    motivation_coach
)

# Import our four tasks
from tasks import (
    fitness_analysis_task,
    workout_plan_task,
    diet_plan_task,
    motivation_task
)

# Assign each task to its respective agent
fitness_analysis_task.agent = fitness_analyzer
workout_plan_task.agent = workout_planner
diet_plan_task.agent = nutrition_coach
motivation_task.agent = motivation_coach

# Create the Crew
fitness_crew = Crew(
    agents=[fitness_analyzer, workout_planner, nutrition_coach, motivation_coach],
    tasks=[fitness_analysis_task, workout_plan_task, diet_plan_task, motivation_task],
    process=Process.sequential,
    verbose=True
)


# Function to execute the AI Fitness Planner
def generate_fitness_plan(user_data):
    result = fitness_crew.kickoff(inputs=user_data)

    # Join all four reports (str(result) gives only the last one)
    return "\n\n---\n\n".join(task.raw for task in result.tasks_output)