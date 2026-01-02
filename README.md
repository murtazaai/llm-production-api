# 🚀 LLM Production API - Enterprise-Grade REST API for Language Models

A production-ready REST API built with FastAPI that provides secure, scalable access to OpenAI's language models. Features authentication, rate limiting, comprehensive logging, and enterprise-grade error handling.

![Python](https://img.shields.io/badge/python-3.11+-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.109+-green.svg)
![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4-orange.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

## 🎯 Features

### Core Functionality

- **💬 Chat Completions**: Full conversational AI with context support
- **📝 Text Summarization**: Automated text summarization endpoint
- **🔄 Multiple Models**: Support for GPT-3.5-turbo, GPT-4, and GPT-4-turbo
- **⚡ Async Processing**: Non-blocking async request handling

### Production Features

- **🔐 API Key Authentication**: Secure endpoint access control
- **⏱️ Rate Limiting**: Configurable per-minute request limits
- **📊 Request Logging**: Comprehensive request/response logging
- **🛡️ Error Handling**: Global exception handling with detailed errors
- **💊 Health Checks**: Monitoring endpoint for uptime verification
- **📖 Auto Documentation**: Interactive Swagger UI and ReDoc
- **🐳 Docker Support**: Containerized deployment ready
- **⚙️ Environment Config**: Secure configuration via environment variables

## 🏗️ Architecture

```
┌─────────────┐
│   Client    │
└──────┬──────┘
       │
       ▼
┌─────────────────────────────────┐
│     CORS Middleware             │
└─────────────────────────────────┘
       │
       ▼
┌─────────────────────────────────┐
│   Logging Middleware            │
└─────────────────────────────────┘
       │
       ▼
┌─────────────────────────────────┐
│  Auth Middleware (API Key)      │
└─────────────────────────────────┘
       │
       ▼
┌─────────────────────────────────┐
│   Rate Limiter                  │
└─────────────────────────────────┘
       │
       ▼
┌─────────────────────────────────┐
│   API Routes                    │
│   ├── /health                   │
│   ├── /chat                     │
│   ├── /summarize                │
│   └── /models                   │
└─────────────────────────────────┘
       │
       ▼
┌─────────────────────────────────┐
│   OpenAI API                    │
└─────────────────────────────────┘
```

## 🚀 Live Demo

[API Documentation](https://your-deployed-api.com/docs)

## 📋 Prerequisites

- Python 3.11 or higher
- OpenAI API key ([Get one here](https://platform.openai.com/api-keys))
- (Optional) Docker for containerized deployment

## 🏃 Quick Start

### Local Development

```bash
# Clone the repository
git clone https://github.com/murtazaai/llm-production-api.git
cd llm-production-api

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your API keys

# Run the server
uvicorn app.main:app --reload --port 8000
```

**Access the API:**

- API Base: http://localhost:8000
- Interactive Docs: http://localhost:8000/docs
- Alternative Docs: http://localhost:8000/redoc

### Docker Deployment

```bash
# Build image
docker build -t llm-api .

# Run container
docker run -p 8000:8000 --env-file .env llm-api
```

## 🔧 Configuration

### Environment Variables

Create a `.env` file with the following variables:

```bash
# OpenAI Configuration
OPENAI_API_KEY=sk-your-openai-key-here

# API Security
API_KEY=your-secret-api-key-here

# Model Configuration
DEFAULT_MODEL=gpt-3.5-turbo
MAX_TOKENS=1000

# Rate Limiting
RATE_LIMIT_PER_MINUTE=20

# Application
APP_NAME=LLM Production API
APP_VERSION=1.0.0
```

## 📡 API Endpoints

### Health Check

```http
GET /api/v1/health
```

**Response:**

```json
{
  "status": "healthy",
  "version": "1.0.0",
  "timestamp": "2024-01-15 10:30:00"
}
```

### Chat Completion

```http
POST /api/v1/chat
Headers: X-API-Key: your-api-key
```

**Request Body:**

```json
{
  "messages": [
    { "role": "system", "content": "You are a helpful assistant" },
    { "role": "user", "content": "What is FastAPI?" }
  ],
  "model": "gpt-3.5-turbo",
  "temperature": 0.7,
  "max_tokens": 500
}
```

**Response:**

```json
{
  "response": "FastAPI is a modern, fast web framework...",
  "model": "gpt-3.5-turbo-0125",
  "tokens_used": 156,
  "finish_reason": "stop"
}
```

### Text Summarization

```http
POST /api/v1/summarize?text=Your long text here
Headers: X-API-Key: your-api-key
```

**Response:**

```json
{
  "response": "Summary of the provided text...",
  "model": "gpt-3.5-turbo",
  "tokens_used": 89,
  "finish_reason": "stop"
}
```

### List Models

```http
GET /api/v1/models
Headers: X-API-Key: your-api-key
```

**Response:**

```json
{
  "models": [
    {
      "name": "gpt-3.5-turbo",
      "description": "Fast and efficient for most tasks"
    },
    {
      "name": "gpt-4",
      "description": "Most capable model, best for complex tasks"
    }
  ]
}
```

## 💻 Usage Examples

### Python

```python
import requests

API_URL = "http://localhost:8000/api/v1"
API_KEY = "your-api-key-here"

headers = {
    "X-API-Key": API_KEY,
    "Content-Type": "application/json"
}

# Chat completion
response = requests.post(
    f"{API_URL}/chat",
    headers=headers,
    json={
        "messages": [
            {"role": "user", "content": "Explain quantum computing"}
        ],
        "model": "gpt-3.5-turbo",
        "temperature": 0.7
    }
)

result = response.json()
print(result["response"])
print(f"Tokens used: {result['tokens_used']}")
```

### JavaScript (Node.js)

```javascript
const axios = require("axios");

const API_URL = "http://localhost:8000/api/v1";
const API_KEY = "your-api-key-here";

async function chat(message) {
  try {
    const response = await axios.post(
      `${API_URL}/chat`,
      {
        messages: [{ role: "user", content: message }],
        model: "gpt-3.5-turbo",
      },
      {
        headers: {
          "X-API-Key": API_KEY,
          "Content-Type": "application/json",
        },
      }
    );

    console.log(response.data.response);
    console.log(`Tokens: ${response.data.tokens_used}`);
  } catch (error) {
    console.error("Error:", error.response.data);
  }
}

chat("What is machine learning?");
```

### cURL

```bash
# Health check
curl http://localhost:8000/api/v1/health

# Chat completion
curl -X POST "http://localhost:8000/api/v1/chat" \
  -H "X-API-Key: your-api-key-here" \
  -H "Content-Type: application/json" \
  -d '{
    "messages": [
      {"role": "user", "content": "Hello, how are you?"}
    ],
    "model": "gpt-3.5-turbo",
    "temperature": 0.7
  }'

# Summarize text
curl -X POST "http://localhost:8000/api/v1/summarize" \
  -H "X-API-Key: your-api-key-here" \
  -G --data-urlencode "text=Your very long text that needs to be summarized..."
```

## 🏗️ Project Structure

```
llm-production-api/
│
├── app/
│   ├── __init__.py          # Package initializer
│   ├── main.py              # FastAPI application
│   ├── config.py            # Configuration management
│   ├── models.py            # Pydantic models
│   ├── routes.py            # API route handlers
│   └── middleware.py        # Custom middleware
│
├── requirements.txt         # Python dependencies
├── .env.example            # Example environment variables
├── .env                    # Actual environment variables (gitignored)
├── .gitignore             # Git ignore rules
├── Dockerfile             # Docker configuration
└── README.md              # This file
```

## 🔒 Security Features

### Authentication

- API key validation on all protected endpoints
- Header-based authentication (`X-API-Key`)
- Public endpoints: `/`, `/docs`, `/redoc`, `/api/v1/health`

### Rate Limiting

- Per-IP rate limiting using SlowAPI
- Configurable limits (default: 20 requests/minute)
- HTTP 429 responses when exceeded

### Input Validation

- Pydantic models for request validation
- Type checking and constraints
- Automatic error responses for invalid inputs

### Error Handling

- Global exception handler
- Detailed error messages (development)
- Generic error messages (production)
- Timestamp tracking for all errors

## 📊 Monitoring & Logging

### Request Logging

Every request is logged with:

- Timestamp
- HTTP method and path
- Response status code
- Processing time
- Client IP (via rate limiter)

### Response Headers

- `X-Process-Time`: Request processing duration
- Standard CORS headers
- Custom application headers

### Health Monitoring

```bash
# Check API health
curl http://localhost:8000/api/v1/health

# Response indicates:
# - Service status
# - Version number
# - Current timestamp
```

## 🚀 Deployment

### Heroku

```bash
# Install Heroku CLI and login
heroku login

# Create app
heroku create your-app-name

# Set environment variables
heroku config:set OPENAI_API_KEY=your-key
heroku config:set API_KEY=your-secret-key

# Deploy
git push heroku main
```

### Railway

```bash
# Install Railway CLI
npm install -g @railway/cli

# Initialize and deploy
railway init
railway up
```

### AWS/GCP/Azure

Use the provided Dockerfile with your cloud provider's container service:

- AWS: Elastic Container Service (ECS)
- GCP: Cloud Run
- Azure: Container Instances

## 📈 Performance

- **Response Time**: < 3 seconds (depends on OpenAI)
- **Concurrent Requests**: Supports async handling
- **Rate Limit**: 20 requests/minute (configurable)
- **Uptime**: Designed for 99.9% availability

## 🛣️ Roadmap

- [ ] Database integration for request logging
- [ ] User authentication with JWT tokens
- [ ] Streaming responses support
- [ ] Caching layer (Redis)
- [ ] Prometheus metrics export
- [ ] WebSocket support for real-time chat
- [ ] Multiple LLM provider support (Anthropic, Cohere)
- [ ] Token usage tracking and billing
- [ ] Admin dashboard
- [ ] Batch processing endpoint

## 🧪 Testing

```bash
# Install testing dependencies
pip install pytest httpx

# Run tests
pytest tests/

# With coverage
pytest --cov=app tests/
```

## 🤝 Contributing

Contributions welcome! Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👤 Author

**Murtaza Ali Imtiaz**

- LinkedIn: [LinkedIn Profile](https://linkedin.com/in/murtazai)
- GitHub: [@murtazaai](https://github.com/murtazaai)
- Portfolio: [murtazai.com](https://murtazai.com)

## 🙏 Acknowledgments

- [FastAPI](https://fastapi.tiangolo.com/) - Modern Python web framework
- [OpenAI](https://openai.com/) - Language model API
- [Uvicorn](https://www.uvicorn.org/) - ASGI server
- [Pydantic](https://pydantic-docs.helpmanual.io/) - Data validation
- [SlowAPI](https://github.com/laurentS/slowapi) - Rate limiting

## 📚 Additional Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [OpenAI API Reference](https://platform.openai.com/docs/api-reference)
- [REST API Best Practices](https://restfulapi.net/)
- [Async Python Guide](https://realpython.com/async-io-python/)

## 🐛 Troubleshooting

### Common Issues

**Issue**: `401 Unauthorized`

- **Solution**: Ensure `X-API-Key` header is included and matches `.env` value

**Issue**: `429 Too Many Requests`

- **Solution**: You've exceeded rate limit. Wait 60 seconds or increase limit in config

**Issue**: `500 Internal Server Error`

- **Solution**: Check logs for details. Verify OpenAI API key is valid and has credits

**Issue**: Import errors

- **Solution**: Ensure all dependencies installed: `pip install -r requirements.txt`
