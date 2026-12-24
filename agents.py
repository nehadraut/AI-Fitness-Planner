from crewai import Agent, LLM
import os
from dotenv import load_dotenv

# Load API key from .env
load_dotenv()

# Configure OpenRouter LLM
llm = LLM(
    model="openai/gpt-4o-mini",
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)

# Agent 1: Fitness Analyzer
fitness_analyzer = Agent(
    role="Fitness Analyzer",
    goal="Analyze the user's fitness profile, strengths, limits and health concerns.",
    backstory="You are a careful fitness assessor who never ignores injuries.",
    llm=llm,
    verbose=True
)

# Agent 2: Workout Planner
workout_planner = Agent(
    role="Workout Planner",
    goal="Create a safe and realistic weekly workout plan.",
    backstory="You are a patient trainer who matches exercises to each person's level.",
    llm=llm,
    verbose=True
)

# Agent 3: Nutrition Coach
nutrition_coach = Agent(
    role="Nutrition Coach",
    goal="Suggest balanced and affordable meals that support the workout plan.",
    backstory="You are a practical nutrition coach who avoids extreme diets.",
    llm=llm,
    verbose=True
)

# Agent 4: Motivation Coach
motivation_coach = Agent(
    role="Motivation Coach",
    goal="Help the user stay consistent and track progress.",
    backstory="You are a supportive coach who builds small, lasting habits.",
    llm=llm,
    verbose=True
)

print("All four AI agents created successfully!")