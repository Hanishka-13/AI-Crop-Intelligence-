"""
AI Crop Intelligence Modules Package

This package contains all the core modules for the AI-powered crop intelligence system.
Each module provides specific functionality for smart farming decisions.
"""

# Import all modules to make them available
from . import disease_detection
from . import crop_recommendation
from . import cure_recommendation
from . import growth_prediction
from . import yield_forecasting
from . import price_prediction
from . import profit_calculator
from . import climate_simulation
from . import fertilizer_irrigation
from . import sustainability_score
from . import voice_assistant
from . import geo_integration

__all__ = [
    'disease_detection',
    'crop_recommendation', 
    'cure_recommendation',
    'growth_prediction',
    'yield_forecasting',
    'price_prediction',
    'profit_calculator',
    'climate_simulation',
    'fertilizer_irrigation',
    'sustainability_score',
    'voice_assistant',
    'geo_integration'
]

__version__ = "1.0.0"
__author__ = "AI Crop Intelligence Team"
import streamlit as st
