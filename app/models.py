from pydantic import BaseModel, Field
from typing import Optional, List
from enum import Enum

class ModelType(str, Enum):
    """Available OpenAI models"""
    GPT_35_TURBO = "gpt-3.5-turbo"
    GPT_4 = "gpt-4"
    GPT_4_TURBO = "gpt-4-turbo-preview"

class Message(BaseModel):
    """Chat message model"""
    role: str = Field(..., description="Role: system, user, or assistant")
    content: str = Field(..., description="Message content")

class ChatRequest(BaseModel):
    """Chat completion request"""
    messages: List[Message] = Field(..., description="List of messages")
    model: ModelType = Field(default=ModelType.GPT_35_TURBO, description="Model to use")
    temperature: float = Field(default=0.7, ge=0, le=2, description="Sampling temperature")
    max_tokens: Optional[int] = Field(default=None, description="Max tokens to generate")
    stream: bool = Field(default=False, description="Stream response")
    
    class Config:
        json_schema_extra = {
            "example": {
                "messages": [
                    {"role": "user", "content": "What is the capital of France?"}
                ],
                "model": "gpt-3.5-turbo",
                "temperature": 0.7
            }
        }

class ChatResponse(BaseModel):
    """Chat completion response"""
    response: str = Field(..., description="Generated response")
    model: str = Field(..., description="Model used")
    tokens_used: int = Field(..., description="Total tokens used")
    finish_reason: str = Field(..., description="Reason for completion")

class HealthResponse(BaseModel):
    """Health check response"""
    status: str
    version: str
    timestamp: str

class ErrorResponse(BaseModel):
    """Error response"""
    error: str
    detail: Optional[str] = None
    timestamp: str