from fastapi import APIRouter, HTTPException, status, Request
from openai import OpenAI
import time
import logging
from .models import ChatRequest, ChatResponse, HealthResponse, ErrorResponse
from .config import get_settings
from .middleware import limiter

settings = get_settings()
logger = logging.getLogger(__name__)

router = APIRouter()

# Initialize OpenAI client
client = OpenAI(api_key=settings.OPENAI_API_KEY)

@router.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint"""
    return HealthResponse(
        status="healthy",
        version=settings.APP_VERSION,
        timestamp=time.strftime("%Y-%m-%d %H:%M:%S")
    )

@router.post("/chat", response_model=ChatResponse, responses={
    429: {"model": ErrorResponse},
    500: {"model": ErrorResponse}
})
@limiter.limit(f"{settings.RATE_LIMIT_PER_MINUTE}/minute")
async def chat_completion(request: Request, chat_request: ChatRequest):
    """
    Generate chat completion using OpenAI
    
    - **messages**: List of chat messages
    - **model**: OpenAI model to use
    - **temperature**: Sampling temperature (0-2)
    - **max_tokens**: Maximum tokens to generate
    """
    try:
        logger.info(f"Chat request: model={chat_request.model}, messages={len(chat_request.messages)}")
        
        # Prepare messages
        messages = [{"role": msg.role, "content": msg.content} for msg in chat_request.messages]
        
        # Call OpenAI
        response = client.chat.completions.create(
            model=chat_request.model.value,
            messages=messages,
            temperature=chat_request.temperature,
            max_tokens=chat_request.max_tokens or settings.MAX_TOKENS
        )
        
        # Extract response
        result = ChatResponse(
            response=response.choices[0].message.content,
            model=response.model,
            tokens_used=response.usage.total_tokens,
            finish_reason=response.choices[0].finish_reason
        )
        
        logger.info(f"Chat response: tokens={result.tokens_used}, finish={result.finish_reason}")
        
        return result
        
    except Exception as e:
        logger.error(f"Error in chat completion: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error generating response: {str(e)}"
        )

@router.post("/summarize", response_model=ChatResponse)
@limiter.limit(f"{settings.RATE_LIMIT_PER_MINUTE}/minute")
async def summarize_text(request: Request, text: str):
    """
    Summarize provided text
    
    - **text**: Text to summarize
    """
    try:
        messages = [
            {"role": "system", "content": "You are a helpful assistant that summarizes text concisely."},
            {"role": "user", "content": f"Please summarize the following text:\n\n{text}"}
        ]
        
        response = client.chat.completions.create(
            model=settings.DEFAULT_MODEL,
            messages=messages,
            temperature=0.3,
            max_tokens=500
        )
        
        return ChatResponse(
            response=response.choices[0].message.content,
            model=response.model,
            tokens_used=response.usage.total_tokens,
            finish_reason=response.choices[0].finish_reason
        )
        
    except Exception as e:
        logger.error(f"Error in summarization: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error summarizing text: {str(e)}"
        )

@router.get("/models")
async def list_models():
    """List available models"""
    return {
        "models": [
            {"name": "gpt-3.5-turbo", "description": "Fast and efficient for most tasks"},
            {"name": "gpt-4", "description": "Most capable model, best for complex tasks"},
            {"name": "gpt-4-turbo-preview", "description": "Latest GPT-4 with improved performance"}
        ]
    }