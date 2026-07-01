from dotenv import load_dotenv
load_dotenv()

import os
import json
import requests
from google import genai
from pydantic import BaseModel, Field
from typing import List, Optional

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

# Step 1: define your pydantic model — what shape do you want the output to be?
class WeatherResponse(BaseModel):
    city: str = Field(...,description="The city name")
    condition: str = Field(...,description="Weather condition e.g. Sunny, Cloudy")
    temperature: str = Field(...,description="The temperature with unit e.g. 34°C")
    summary: str = Field(...,description="A friendly one sentence summary of the weather")


# Step 2: define your function — what data do you need to call the function?
def get_weather(city: str):
    response = requests.get(f"https://wttr.in/{city.lower()}?format=%C+%t")
    if response.status_code == 200:
        return f"The weather in {city} is {response.text}"
    else:
        return f"Error: {response.status_code}"

available_functions = {
    "get_weather": get_weather
}

weather_tool = {
    "type": "function",
    "name": "get_weather",
    "description": "Gets the current temperature for the given location",
    "parameters": {
        "type": "object",
        "properties": {
            "city": {
                "type": "string",
                "description": "The city to get the weather for"
            }
        },
        "required": ["city"]
    }
}

def main():
    user_input = input("Enter a prompt: ")
    previous_id = None

    while True:
        interaction = client.interactions.create(
            model="gemini-3.5-flash",
            input=user_input,
            tools=[weather_tool],
            previous_interaction_id=previous_id,
            response_format = {
                "type":"text",
                "mime_type":"application/json",
                "schema": WeatherResponse.model_json_schema() # convert the pydantic model to a json schema
            }
        )
        print(f"Interaction Data is: {interaction}")

        function_results = []

        for step in interaction.steps:
            if step.type == "function_call":
                fn = available_functions[step.name]
                result = fn(**step.arguments)
                print(f"Function {step.name} called with arguments {step.arguments} and returned {result}")
                function_results.append({
                    "type": "function_result",
                    "name": step.name,
                    "call_id": step.id,
                    "result": [{"type": "text", "text": json.dumps(result)}]
                })

        if not function_results:
            print(interaction.output_text)
            weather_response = WeatherResponse.model_validate_json(interaction.output_text)
            print(f"Weather response is: {weather_response}")
            print(f"City: {weather_response.city}")
            print(f"Condition: {weather_response.condition}")
            print(f"Temperature: {weather_response.temperature}")
            print(f"Summary: {weather_response.summary}")
            break

        user_input = function_results
        previous_id = interaction.id

if __name__ == "__main__":
    main()