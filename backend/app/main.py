"""
FastAPI main application for String Calculator.
Provides REST API endpoints for the String Calculator functionality.

Author: Rakshith Vikramraj
Version: 1.0
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional

from .string_calculator import StringCalculator
from .exceptions import NegativeNumberException

app = FastAPI(
    title="String Calculator API",
    description="A REST API for the String Calculator Kata implementation",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Configure CORS for frontend integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000", "http://localhost:5173", "http://127.0.0.1:5173"],  # React dev server
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize the String Calculator
calculator = StringCalculator()


class CalculateRequest(BaseModel):
    """Request model for the calculate endpoint."""
    numbers: str
    
    class Config:
        schema_extra = {
            "example": {
                "numbers": "1,2,3"
            }
        }


class CalculateResponse(BaseModel):
    """Response model for the calculate endpoint."""
    result: int
    input: str
    success: bool = True
    
    class Config:
        schema_extra = {
            "example": {
                "result": 6,
                "input": "1,2,3",
                "success": True
            }
        }


class ErrorResponse(BaseModel):
    """Error response model."""
    success: bool = False
    error: str
    input: str
    
    class Config:
        schema_extra = {
            "example": {
                "success": False,
                "error": "Negative numbers not allowed: -1, -2",
                "input": "1,-1,-2,3"
            }
        }


@app.get("/")
async def root():
    """Root endpoint with API information."""
    return {
        "message": "String Calculator API",
        "version": "1.0.0",
        "endpoints": {
            "calculate": "/calculate",
            "health": "/health",
            "docs": "/docs"
        }
    }


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "service": "string-calculator-api"}


@app.post("/calculate", response_model=CalculateResponse)
async def calculate(request: CalculateRequest):
    """
    Calculate the sum of numbers in a string.
    
    Supports:
    - Empty strings (returns 0)
    - Single and multiple numbers
    - Custom delimiters: //[delimiter]\\nnumbers
    - Multiple delimiters: //[delim1][delim2]\\nnumbers
    - Multi-character delimiters
    - Numbers >= 1000 are ignored
    - Throws exception for negative numbers
    """
    try:
        result = calculator.add(request.numbers)
        return CalculateResponse(
            result=result,
            input=request.numbers,
            success=True
        )
    except NegativeNumberException as e:
        raise HTTPException(
            status_code=400,
            detail={
                "success": False,
                "error": str(e),
                "input": request.numbers
            }
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail={
                "success": False,
                "error": f"Internal server error: {str(e)}",
                "input": request.numbers
            }
        )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
