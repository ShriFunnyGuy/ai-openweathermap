"""
Weather AI Chat Assistant
A Flask web application that combines Azure OpenAI with real-time weather data
to provide an intelligent conversational weather assistant.
"""

# Import required libraries
from flask import Flask, render_template, request, jsonify
from openai import AzureOpenAI
import requests
import json
import os
from dotenv import load_dotenv

# Load environment-specific configuration based on FLASK_ENV
# This allows different configurations for development, testing, and production
env = os.getenv('FLASK_ENV', 'development')
if env == 'production':
    load_dotenv('.env.production')
elif env == 'testing':
    load_dotenv('.env.test')
else:
    load_dotenv('.env.development')

# Initialize Flask application
app = Flask(__name__)
app.config['DEBUG'] = os.getenv('FLASK_DEBUG', 'False') == 'True'

# Initialize Azure OpenAI client with credentials from environment variables
# This client handles all AI interactions for generating intelligent responses
client = AzureOpenAI(
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
    api_key=os.getenv("AZURE_OPENAI_API_KEY"), 
    api_version="2024-02-01"
)


def get_weather(city):
    """
    Fetch current weather data for a specified city from OpenWeatherMap API.
    
    Args:
        city (str): Name of the city to get weather information for
        
    Returns:
        dict: Weather data containing city name, temperature, description, and humidity
        
    Raises:
        requests.exceptions.RequestException: If API call fails
        KeyError: If expected data is missing from API response
    """
    # Call OpenWeatherMap API with metric units (Celsius)
    weather_data = requests.get(
        f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={os.getenv('OPENWEATHER_API_KEY')}&units=metric"
    ).json()
    
    # Extract and return relevant weather information
    return {
        "city": weather_data["name"],
        "temp": weather_data["main"]["temp"],
        "description": weather_data["weather"][0]["description"],
        "humidity": weather_data["main"]["humidity"]
    }


# Define function schema for Azure OpenAI function calling
# This tells the AI model what parameters the get_weather function expects
functions = [{
    "name": "get_weather",
    "description": "Get current weather for a city",
    "parameters": {
        "type": "object",
        "properties": {
            "city": {"type": "string", "description": "City name"}
        },
        "required": ["city"]
    }
}]    


@app.route('/')
def home():
    """
    Serve the main chat interface HTML page.
    
    Returns:
        HTML: Rendered index.html template
    """
    return render_template('index.html')


@app.route('/chat', methods=['POST'])
def chat():
    """
    Handle chat messages and generate AI responses with weather data.
    
    This endpoint processes user messages, determines if weather data is needed,
    fetches it if required, and returns an AI-generated response.
    
    Request Body:
        JSON with 'message' field containing user's question
        
    Returns:
        JSON: Object containing 'response' field with AI-generated answer
        
    Process:
        1. Send user message to Azure OpenAI
        2. Check if AI wants to call get_weather function
        3. If yes, fetch weather data and send back to AI for final response
        4. If no, return AI's direct response
    """
    # Extract user message from request
    user_message = request.json['message']
    
    # First AI call: Analyze user message and determine if weather data is needed
    response = client.chat.completions.create(
        model="gpt-5-chat",
        messages=[{"role": "user", "content": user_message}],
        functions=functions,
        function_call="auto"  # Let AI decide if it needs to call a function
    )
    
    message = response.choices[0].message
    
    # Check if AI wants to call the get_weather function
    if message.function_call:
        # Parse the function arguments (city name) from AI response
        func_args = json.loads(message.function_call.arguments)
        
        # Fetch actual weather data from OpenWeatherMap API
        weather_data = get_weather(func_args["city"])
        
        # Second AI call: Send weather data back to AI for natural language response
        final_response = client.chat.completions.create(
            model="gpt-5-chat",
            messages=[
                {"role": "user", "content": user_message},
                {"role": "function", "name": "get_weather", "content": json.dumps(weather_data)}
            ]
        )
        return jsonify({"response": final_response.choices[0].message.content})
    else:
        # AI didn't need weather data, return direct response
        return jsonify({"response": message.content})


# Application entry point
if __name__ == '__main__':
    # Get port and debug settings from environment variables
    port = int(os.getenv('PORT', 5000))
    debug = os.getenv('FLASK_DEBUG', 'False') == 'True'
    
    # Start Flask development server
    app.run(debug=debug, port=port)