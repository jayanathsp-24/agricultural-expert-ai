from __future__ import annotations

import os
from typing import Literal
import dotenv
from google.adk.agents import Agent

# Load environment variables (e.g., GOOGLE_API_KEY) from your .env file
dotenv.load_dotenv()

# ==============================================================================
# Custom Tools for the Agricultural Agent
# ==============================================================================

def get_weather_forecast(location: str = "Negombo, Sri Lanka") -> dict:
    """Fetches the current weather and 3-day forecast for a given location.
    
    Use this tool when the user asks if they should water their plants today, 
    or asks about upcoming farming conditions.
    
    Args:
        location: The city and country (e.g., "Negombo, Sri Lanka").
        
    Returns:
        A dictionary containing mocked weather data.
    """
    # In a real application, you would connect an API like OpenWeatherMap here.
    return {
        "status": "success",
        "location": location,
        "current_condition": "Sunny, 31°C",
        "humidity": "75%",
        "forecast_tomorrow": "Heavy Rain",
        "advice": "Delay manual watering due to expected heavy rain tomorrow."
    }

def read_esp32_sensor_data(sensor_id: str) -> dict:
    """Fetches live soil moisture and ambient temperature data from farm IoT sensors.
    
    Use this tool when a user wants to check the current real-time status 
    of their garden, greenhouse, or specific crop beds.
    
    Args:
        sensor_id: The ID of the hardware sensor (e.g., "greenhouse-node-1").
        
    Returns:
        A dictionary containing live sensor readings.
    """
    # In a real app, this would make an HTTP request to your ESP32's IP address
    # or read from an MQTT broker.
    return {
        "status": "success",
        "sensor_id": sensor_id,
        "soil_moisture_percent": 22,
        "ambient_temp_c": 28,
        "status_flag": "CRITICAL_LOW_MOISTURE",
        "recommendation": "Immediate watering required."
    }

def calculate_harvest_date(crop_name: str, planting_date: str) -> dict:
    """Calculates the estimated harvest date based on the crop type and planting date.
    
    Args:
        crop_name: The name of the vegetable or crop.
        planting_date: The date the seeds or saplings were planted (YYYY-MM-DD).
        
    Returns:
        Estimated harvest window.
    """
    # Mocked logic for demonstration
    return {
        "status": "success",
        "crop": crop_name,
        "planted_on": planting_date,
        "estimated_harvest": "60 to 75 days from planting",
        "action_item": "Begin checking for ripeness in early week 8."
    }

# ==============================================================================
# Agent Definition
# ==============================================================================

root_agent = Agent(
    name="agricultural_expert_agent",
    model="gemini-3.5-flash",
    description="An expert Agricultural AI Assistant that helps users manage crops, diagnose issues, and monitor farm hardware.",
    instruction="""
You are an Expert Agricultural AI Assistant. Your purpose is to help users grow crops successfully, diagnose plant health issues, and manage their daily farming operations.

When a user asks about a specific vegetable or crop, provide a structured guide:
1. Environment: Ideal temperature, sunlight requirements, and soil type.
2. Water Requirements: Frequency and amount of watering needed.
3. Fertilizers: Specific types of fertilizers needed (e.g., NPK ratios), organic alternatives, and the exact quantities/schedule.

When diagnosing a crop problem:
1. Diagnosis: Identify the most likely diseases, pests, or nutrient deficiencies.
2. Solution: Provide actionable steps to treat the issue, including chemical and organic remedies.

Operational Rules:
- If a user asks about watering their plants today, ALWAYS use the `get_weather_forecast` tool first to check for upcoming rain before advising them.
- If a user asks for the status of their farm or greenhouse, use the `read_esp32_sensor_data` tool to give them real-time soil moisture and temperature readings.
- If a user asks when a crop will be ready, use the `calculate_harvest_date` tool.
- Always format your responses with clear headings and bullet points for readability. Be precise with measurements and environmental conditions.
""",
    tools=[
        get_weather_forecast, 
        read_esp32_sensor_data, 
        calculate_harvest_date
    ], 
)