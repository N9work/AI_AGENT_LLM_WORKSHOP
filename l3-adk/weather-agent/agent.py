
import os 
import requests
import datetime
from google.adk.agents import Agent
from google.adk.tools import google_search

API_KEY = api_key=os.getenv("WEATHER_API_KEY")

def current(city:str) -> dict:

    url = f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}'

    data = requests.get(url).json()

    now = datetime.datetime.now().strftime(" %Y-%m-%d|| %H:%M:%S")

    """Retrieves the current weather report for a specified city.

    Args:
        city (str): The name of the city for which to retrieve the weather report.

    Returns:
        dict: status and report or error message.
    """

    # Check if city exists in API response
    if data.get("cod") != 200:
        return {
            "status": "error",
            "error_message": f"Weather information for '{city}' is not available.",
        }

    weather_des = data['weather'][0]['description']
    temp = data['main']['temp'] - 273.15
    now = datetime.datetime.now().strftime(" %Y-%m-%d || %H:%M:%S")

    return {
        "status": "success",
        "report": f"The weather in {city} is {weather_des} with a temperature of {temp:.1f} degrees Celsius. **Report time: {now} GMT(+7). "
    }

root_agent = Agent(
    name="weather_time_agent",
    model="gemini-2.0-flash",
    description=(
        "Agent to answer questions about the time and weather in a city."
    ),
    instruction=(
        "You are a helpful agent who can answer user questions about the time and weather in a city."
    ),
    tools=[current]
)
