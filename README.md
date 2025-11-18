# Weather AI Chat Assistant

An intelligent weather chatbot powered by Azure OpenAI and OpenWeatherMap API. Ask questions about the weather in any city and get real-time responses with AI-powered insights.

## Features

- 🤖 AI-powered conversational interface using Azure OpenAI GPT-5
- 🌦️ Real-time weather data from OpenWeatherMap API
- 🔄 Function calling to dynamically fetch weather information
- 💬 Interactive chat interface
- 🎨 Clean and simple web UI

## Prerequisites

- Python 3.8+
- Azure OpenAI account with GPT model deployment
- OpenWeatherMap API key

## Installation

1. Clone the repository:
```bash
git clone <your-repo-url>
cd WEATHERAI
```

2. Install required packages:
```bash
pip install flask openai requests python-dotenv
```

3. Create a `.env` file in the project root:
```env
# Azure OpenAI Configuration
AZURE_OPENAI_ENDPOINT=your_azure_endpoint_here
AZURE_OPENAI_API_KEY=your_azure_api_key_here

# OpenWeatherMap API Configuration
OPENWEATHER_API_KEY=your_openweather_api_key_here
```

**Important:** Never commit the `.env` file to version control. It's already listed in `.gitignore`.

## Configuration

### Azure OpenAI Setup
1. Create an Azure OpenAI resource in the Azure Portal
2. Deploy a GPT model (e.g., gpt-4, gpt-35-turbo)
3. Copy your endpoint URL and API key to `.env`
4. Update the model name in `app.py` if using a different deployment name

### OpenWeatherMap Setup
1. Sign up at [OpenWeatherMap](https://openweathermap.org/api)
2. Get your free API key
3. Add it to the `.env` file

## Usage

1. Start the Flask application:
```bash
python app.py
```

2. Open your browser and navigate to:
```
http://localhost:5000
```

3. Ask weather-related questions:
   - "What's the weather in Chennai?"
   - "How's the temperature in New York?"
   - "Tell me about the weather in London"

## Project Structure

```
WEATHERAI/
│
├── app.py              # Main Flask application
├── .env                # Environment variables (not in git)
├── .gitignore          # Git ignore rules
├── README.md           # This file
│
└── templates/
    └── index.html      # Web interface
```

## How It Works

1. User sends a message through the web interface
2. Flask backend receives the message
3. Azure OpenAI analyzes the message and determines if weather data is needed
4. If needed, the AI triggers the `get_weather()` function
5. Weather data is fetched from OpenWeatherMap API
6. AI generates a natural language response with the weather data
7. Response is displayed to the user

## API Endpoints

- `GET /` - Serves the main chat interface
- `POST /chat` - Handles chat messages and returns AI responses

## Technologies Used

- **Flask** - Web framework
- **Azure OpenAI** - AI language model
- **OpenWeatherMap API** - Weather data provider
- **python-dotenv** - Environment variable management

## Security Best Practices

✅ API keys stored in `.env` file  
✅ `.env` file excluded from git  
✅ Environment variables loaded securely  
❌ Never hardcode API keys in source code  

## Troubleshooting

### APIConnectionError
- Check that `AZURE_OPENAI_ENDPOINT` and `AZURE_OPENAI_API_KEY` are correctly set in `.env`
- Verify your Azure OpenAI deployment is active
- Ensure the model name in `app.py` matches your deployment name

### Weather data not fetching
- Verify your `OPENWEATHER_API_KEY` is valid
- Check the city name spelling
- Ensure you have an active internet connection

## License

MIT License - Feel free to use this project for learning and development.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Author

Built with ❤️ using Azure OpenAI and Flask
