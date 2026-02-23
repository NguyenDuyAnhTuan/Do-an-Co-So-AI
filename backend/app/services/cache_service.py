"""
Simple in-memory caching service
"""
from typing import Any, Optional
from datetime import datetime, timedelta
import hashlib
import json

class CacheService:
    """Simple in-memory cache with TTL"""
    
    def __init__(self):
        self.cache = {}  # {key: {"value": Any, "expires": datetime}}
    
    def _generate_key(self, prefix: str, *args, **kwargs) -> str:
        """Generate cache key from arguments"""
        data = f"{prefix}:{str(args)}:{str(sorted(kwargs.items()))}"
        return hashlib.md5(data.encode()).hexdigest()
    
    def get(self, key: str) -> Optional[Any]:
        """Get value from cache"""
        if key in self.cache:
            entry = self.cache[key]
            if entry["expires"] > datetime.utcnow():
                return entry["value"]
            else:
                # Expired, remove it
                del self.cache[key]
        return None
    
    def set(self, key: str, value: Any, ttl: int = 300):
        """
        Set value in cache
        
        Args:
            key: Cache key
            value: Value to cache
            ttl: Time to live in seconds (default: 5 minutes)
        """
        self.cache[key] = {
            "value": value,
            "expires": datetime.utcnow() + timedelta(seconds=ttl)
        }
    
    def delete(self, key: str):
        """Delete key from cache"""
        if key in self.cache:
            del self.cache[key]
    
    def clear(self):
        """Clear all cache"""
        self.cache.clear()
    
    def clear_expired(self):
        """Remove expired entries"""
        now = datetime.utcnow()
        expired_keys = [
            key for key, entry in self.cache.items()
            if entry["expires"] <= now
        ]
        for key in expired_keys:
            del self.cache[key]

# Singleton instance
cache_service = CacheService()
