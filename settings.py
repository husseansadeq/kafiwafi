# config/settings.py
# Application settings

import os
from dataclasses import dataclass
from typing import Optional


@dataclass
class Settings:
    """Application configuration"""
    
    # API Keys (loaded from secrets.toml or environment)
    gemini_api_key: Optional[str] = None
    deepseek_api_key: Optional[str] = None
    kimi_api_key: Optional[str] = None
    notebooklm_api_key: Optional[str] = None
    
    # App settings
    debug: bool = False
    max_source_length: int = 50000
    max_chapters_per_hour: int = 10
    
    # Safety settings
    block_on_critical: bool = True
    require_patient_context: bool = False
    
    # Performance settings
    cache_enabled: bool = True
    cache_ttl: int = 3600  # seconds
    
    # Database
    database_url: str = "sqlite:///al_kafi_al_wafi.db"
    
    def __post_init__(self):
        # Load from environment if not set
        self.gemini_api_key = self.gemini_api_key or os.getenv("GEMINI_API_KEY")
        self.deepseek_api_key = self.deepseek_api_key or os.getenv("DEEPSEEK_API_KEY")
        self.kimi_api_key = self.kimi_api_key or os.getenv("KIMI_API_KEY")
        self.notebooklm_api_key = self.notebooklm_api_key or os.getenv("NOTEBOOKLM_API_KEY")
    
    @classmethod
    def from_streamlit_secrets(cls):
        """Load settings from Streamlit secrets"""
        try:
            import streamlit as st
            secrets = st.secrets
            
            return cls(
                gemini_api_key=secrets.get("GEMINI_API_KEY"),
                deepseek_api_key=secrets.get("DEEPSEEK_API_KEY"),
                kimi_api_key=secrets.get("KIMI_API_KEY"),
                notebooklm_api_key=secrets.get("NOTEBOOKLM_API_KEY"),
                debug=secrets.get("app", {}).get("debug", False),
                max_source_length=secrets.get("app", {}).get("max_source_length", 50000),
                max_chapters_per_hour=secrets.get("app", {}).get("max_chapters_per_hour", 10),
                block_on_critical=secrets.get("safety", {}).get("block_on_critical", True),
                require_patient_context=secrets.get("safety", {}).get("require_patient_context", False),
                cache_enabled=secrets.get("performance", {}).get("cache_enabled", True),
                cache_ttl=secrets.get("performance", {}).get("cache_ttl", 3600),
            )
        except Exception:
            return cls()
    
    def validate(self) -> list:
        """Validate configuration and return list of issues"""
        issues = []
        
        if not self.gemini_api_key:
            issues.append("GEMINI_API_KEY not set")
        if not self.deepseek_api_key:
            issues.append("DEEPSEEK_API_KEY not set (fallback may fail)")
        if not self.kimi_api_key:
            issues.append("KIMI_API_KEY not set (Arabic synthesis may fail)")
        
        return issues
