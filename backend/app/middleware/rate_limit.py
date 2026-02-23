"""
Rate Limiting Middleware using in-memory cache
"""
from fastapi import HTTPException, Request, status
from starlette.middleware.base import BaseHTTPMiddleware
from collections import defaultdict
from datetime import datetime, timedelta
import time

class RateLimitMiddleware(BaseHTTPMiddleware):
    """Simple in-memory rate limiter"""
    
    def __init__(self, app, calls: int = 60, period: int = 60):
        super().__init__(app)
        self.calls = calls  # Max calls
        self.period = period  # Time period in seconds
        self.cache = defaultdict(list)  # {ip: [timestamps]}
    
    async def dispatch(self, request: Request, call_next):
        # Skip rate limiting for health check
        if request.url.path in ["/health", "/", "/docs", "/openapi.json"]:
            return await call_next(request)
        
        # Get client IP
        client_ip = request.client.host
        
        # Clean old entries
        now = time.time()
        if client_ip in self.cache:
            self.cache[client_ip] = [
                ts for ts in self.cache[client_ip]
                if now - ts < self.period
            ]
        
        # Check rate limit
        if len(self.cache[client_ip]) >= self.calls:
            raise HTTPException(
                status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                detail=f"Rate limit exceeded. Max {self.calls} requests per {self.period} seconds."
            )
        
        # Add current request
        self.cache[client_ip].append(now)
        
        # Process request
        response = await call_next(request)
        return response
