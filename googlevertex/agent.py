from google.adk.agents import Agent

def get_weather(city : str) -> dict:
    city_lower =city.strip().lower()
    if city_lower in ["new delhi","delhi", "noida"]:
        return {
            "status":"success",
            "answer":"Ok.Current temperature in city is 29 degree centigrade "
        }
    else:
        return {
            "status":"error",
            "error_message":"City Not found"

        }





root_agent=Agent(
    name="weather_time_agent",
    description="Agent will give you the temp of the city",
    instruction="You are a agent which return the temp of city",
    model="gemini-2.5-flash-lite",
    tools=[get_weather]
)