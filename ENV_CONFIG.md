# Environment Configuration Guide

This project uses environment-specific configuration files to manage different deployment environments.

## Environment Files

- `.env.example` - Template file (committed to git)
- `.env.development` - Development configuration (committed to git, no secrets)
- `.env.test` - Test/staging configuration (committed to git, no secrets)
- `.env.production` - Production configuration (committed to git, no secrets)
- `.env` - Your local environment file (NOT committed, contains actual secrets)

## Setup Instructions

### For Local Development

1. Copy the template to create your local environment file:
```bash
cp .env.example .env
```

2. Edit `.env` and add your actual API keys:
```env
AZURE_OPENAI_ENDPOINT=https://your-actual-endpoint.cognitiveservices.azure.com/
AZURE_OPENAI_API_KEY=your_actual_api_key
OPENWEATHER_API_KEY=your_actual_weather_key
```

### Running in Different Environments

**Development (default):**
```bash
python app.py
```
or
```bash
set FLASK_ENV=development
python app.py
```

**Test:**
```bash
set FLASK_ENV=testing
python app.py
```

**Production:**
```bash
set FLASK_ENV=production
python app.py
```

## Environment Variables

| Variable | Description | Example |
|----------|-------------|---------|
| `FLASK_ENV` | Environment name | `development`, `testing`, `production` |
| `FLASK_DEBUG` | Enable debug mode | `True`, `False` |
| `AZURE_OPENAI_ENDPOINT` | Azure OpenAI endpoint URL | `https://xxx.cognitiveservices.azure.com/` |
| `AZURE_OPENAI_API_KEY` | Azure OpenAI API key | Your secret key |
| `AZURE_OPENAI_MODEL` | Model deployment name | `gpt-4`, `gpt-5-chat` |
| `OPENWEATHER_API_KEY` | OpenWeatherMap API key | Your secret key |
| `PORT` | Application port | `5000`, `8000` |

## Security Best Practices

✅ **DO:**
- Keep actual secrets in `.env` (not committed)
- Use `.env.example` as a template
- Document all required variables
- Use different API keys for each environment
- Rotate keys regularly

❌ **DON'T:**
- Commit `.env` to git
- Hardcode secrets in code
- Share API keys in chat/email
- Use production keys in development

## Deployment

### Azure App Service
Set environment variables in Azure Portal under Configuration → Application Settings

### Docker
Use docker-compose with env_file or pass variables:
```bash
docker run -e FLASK_ENV=production -e AZURE_OPENAI_API_KEY=xxx ...
```

### GitHub Actions
Store secrets in repository Settings → Secrets and variables → Actions

## Troubleshooting

**Wrong environment loaded?**
- Check `FLASK_ENV` environment variable
- Verify the correct `.env.*` file exists
- Check file naming (no extra spaces or characters)

**API keys not working?**
- Ensure `.env` file exists and has actual values
- Don't use placeholder values like "your_key_here"
- Verify keys are valid in Azure/OpenWeatherMap portals
