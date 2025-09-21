import pandas as pd
import numpy as np
import json
import os
from datetime import datetime, timedelta
from typing import Dict, List, Tuple, Optional, Any
import streamlit as st

class DataProcessor:
    """Central data processing utility for the crop intelligence system"""
    
    def __init__(self):
        self.data_dir = "data"
        self._ensure_data_directory()
    
    def _ensure_data_directory(self):
        """Ensure data directory exists"""
        if not os.path.exists(self.data_dir):
            os.makedirs(self.data_dir)
    
    def load_disease_treatments(self) -> Dict:
        """Load disease treatment database"""
        try:
            with open(f"{self.data_dir}/disease_treatments.json", "r", encoding="utf-8") as f:
                return json.load(f)
        except FileNotFoundError:
            st.error("Disease treatments database not found")
            return {}
        except json.JSONDecodeError:
            st.error("Error reading disease treatments database")
            return {}
    
    def load_crop_data(self) -> Dict:
        """Load crop information database"""
        try:
            with open(f"{self.data_dir}/crop_data.json", "r", encoding="utf-8") as f:
                return json.load(f)
        except FileNotFoundError:
            st.error("Crop data database not found")
            return {}
        except json.JSONDecodeError:
            st.error("Error reading crop data database")
            return {}
    
    def validate_image_upload(self, uploaded_file) -> Tuple[bool, str]:
        """Validate uploaded image file"""
        if uploaded_file is None:
            return False, "No file uploaded"
        
        # Check file size (max 10MB)
        if uploaded_file.size > 10 * 1024 * 1024:
            return False, "File size too large (max 10MB)"
        
        # Check file type
        allowed_types = ['image/jpeg', 'image/jpg', 'image/png']
        if uploaded_file.type not in allowed_types:
            return False, "Invalid file type. Please upload JPEG or PNG images"
        
        return True, "Valid image file"
    
    def preprocess_soil_data(self, soil_data: Dict) -> Dict:
        """Preprocess and validate soil analysis data"""
        processed = {}
        
        # pH validation
        ph = soil_data.get('ph', 7.0)
        processed['ph'] = max(4.0, min(9.0, float(ph)))
        processed['ph_category'] = self._categorize_ph(processed['ph'])
        
        # Nutrient levels
        processed['nitrogen'] = max(0, float(soil_data.get('nitrogen', 0)))
        processed['phosphorus'] = max(0, float(soil_data.get('phosphorus', 0)))
        processed['potassium'] = max(0, float(soil_data.get('potassium', 0)))
        
        # Organic matter
        processed['organic_matter'] = max(0, min(15, float(soil_data.get('organic_matter', 2.5))))
        processed['organic_matter_category'] = self._categorize_organic_matter(processed['organic_matter'])
        
        # Soil texture
        processed['texture'] = soil_data.get('texture', 'Loamy')
        processed['drainage'] = soil_data.get('drainage', 'Good')
        
        return processed
    
    def _categorize_ph(self, ph: float) -> str:
        """Categorize soil pH level"""
        if ph < 5.5:
            return "Strongly Acidic"
        elif ph < 6.0:
            return "Moderately Acidic"
        elif ph < 6.5:
            return "Slightly Acidic"
        elif ph < 7.5:
            return "Neutral"
        elif ph < 8.0:
            return "Slightly Alkaline"
        else:
            return "Strongly Alkaline"
    
    def _categorize_organic_matter(self, om: float) -> str:
        """Categorize organic matter content"""
        if om < 1.0:
            return "Very Low"
        elif om < 2.0:
            return "Low"
        elif om < 3.0:
            return "Moderate"
        elif om < 5.0:
            return "High"
        else:
            return "Very High"
    
    def process_weather_data(self, weather_data: Dict) -> Dict:
        """Process and validate weather data"""
        processed = {}
        
        # Temperature
        temp = float(weather_data.get('temperature', 25))
        processed['temperature'] = temp
        processed['temp_category'] = self._categorize_temperature(temp)
        
        # Rainfall
        rainfall = float(weather_data.get('rainfall', 0))
        processed['rainfall'] = max(0, rainfall)
        processed['rainfall_category'] = self._categorize_rainfall(rainfall)
        
        # Humidity
        humidity = float(weather_data.get('humidity', 60))
        processed['humidity'] = max(0, min(100, humidity))
        processed['humidity_category'] = self._categorize_humidity(humidity)
        
        # Wind speed
        wind_speed = float(weather_data.get('wind_speed', 10))
        processed['wind_speed'] = max(0, wind_speed)
        
        # Calculate heat stress index
        processed['heat_stress_index'] = self._calculate_heat_stress(temp, humidity)
        
        return processed
    
    def _categorize_temperature(self, temp: float) -> str:
        """Categorize temperature level"""
        if temp < 10:
            return "Very Cold"
        elif temp < 20:
            return "Cold"
        elif temp < 30:
            return "Moderate"
        elif temp < 35:
            return "Hot"
        else:
            return "Very Hot"
    
    def _categorize_rainfall(self, rainfall: float) -> str:
        """Categorize rainfall level"""
        if rainfall == 0:
            return "No Rain"
        elif rainfall < 5:
            return "Light Rain"
        elif rainfall < 25:
            return "Moderate Rain"
        elif rainfall < 50:
            return "Heavy Rain"
        else:
            return "Very Heavy Rain"
    
    def _categorize_humidity(self, humidity: float) -> str:
        """Categorize humidity level"""
        if humidity < 30:
            return "Very Low"
        elif humidity < 50:
            return "Low"
        elif humidity < 70:
            return "Moderate"
        elif humidity < 85:
            return "High"
        else:
            return "Very High"
    
    def _calculate_heat_stress(self, temp: float, humidity: float) -> float:
        """Calculate heat stress index"""
        # Simplified heat index calculation
        if temp < 27:
            return 0  # No heat stress
        
        # Heat index approximation
        heat_index = temp + (humidity / 100) * (temp - 27)
        
        if heat_index < 32:
            return 1  # Low stress
        elif heat_index < 40:
            return 2  # Moderate stress
        elif heat_index < 46:
            return 3  # High stress
        else:
            return 4  # Extreme stress
    
    def calculate_growing_degree_days(self, temp_min: float, temp_max: float, 
                                    base_temp: float = 10) -> float:
        """Calculate growing degree days"""
        avg_temp = (temp_min + temp_max) / 2
        return max(0, avg_temp - base_temp)
    
    def process_market_data(self, market_data: Dict) -> Dict:
        """Process market and price data"""
        processed = {}
        
        # Current prices
        processed['current_prices'] = {}
        for commodity, price in market_data.get('prices', {}).items():
            processed['current_prices'][commodity] = max(0, float(price))
        
        # Market trends
        processed['trends'] = market_data.get('trends', {})
        
        # Supply and demand indicators
        processed['supply_level'] = market_data.get('supply_level', 'Normal')
        processed['demand_level'] = market_data.get('demand_level', 'Normal')
        
        # Calculate market volatility index
        if 'price_history' in market_data:
            processed['volatility_index'] = self._calculate_volatility(
                market_data['price_history']
            )
        else:
            processed['volatility_index'] = 0.5  # Default moderate volatility
        
        return processed
    
    def _calculate_volatility(self, price_history: List[float]) -> float:
        """Calculate price volatility index"""
        if len(price_history) < 2:
            return 0
        
        prices = np.array(price_history)
        returns = np.diff(prices) / prices[:-1]
        volatility = np.std(returns)
        
        # Normalize to 0-1 scale
        return min(1.0, volatility * 10)
    
    def generate_crop_calendar(self, location: str, crop_type: str) -> List[Dict]:
        """Generate crop calendar for location and crop type"""
        calendar = []
        
        # Load crop data
        crop_data = self.load_crop_data()
        
        if crop_type in crop_data:
            crop_info = crop_data[crop_type]
            
            # Generate calendar based on crop growth stages
            stages = crop_info.get('growth_stages', [])
            
            current_date = datetime.now()
            for stage in stages:
                calendar.append({
                    'stage': stage['name'],
                    'duration_days': stage['duration'],
                    'activities': stage.get('activities', []),
                    'critical_factors': stage.get('critical_factors', [])
                })
        
        return calendar
    
    def calculate_water_requirements(self, crop_type: str, growth_stage: str, 
                                   weather_data: Dict) -> Dict:
        """Calculate crop water requirements"""
        # Load crop data
        crop_data = self.load_crop_data()
        
        if crop_type not in crop_data:
            return {'error': 'Crop type not found'}
        
        crop_info = crop_data[crop_type]
        base_water_need = crop_info.get('water_requirement', 5.0)  # mm/day
        
        # Adjust for weather conditions
        temp = weather_data.get('temperature', 25)
        humidity = weather_data.get('humidity', 60)
        wind_speed = weather_data.get('wind_speed', 10)
        
        # ET calculation (simplified Penman-Monteith)
        et_factor = 1.0
        
        # Temperature adjustment
        if temp > 25:
            et_factor += (temp - 25) * 0.02
        elif temp < 20:
            et_factor -= (20 - temp) * 0.01
        
        # Humidity adjustment
        if humidity < 50:
            et_factor += (50 - humidity) * 0.005
        
        # Wind adjustment
        if wind_speed > 15:
            et_factor += (wind_speed - 15) * 0.01
        
        # Growth stage adjustment
        stage_multipliers = {
            'seedling': 0.5,
            'vegetative': 1.2,
            'flowering': 1.4,
            'fruit_development': 1.3,
            'maturity': 0.8
        }
        
        stage_key = growth_stage.lower().replace(' ', '_')
        stage_multiplier = stage_multipliers.get(stage_key, 1.0)
        
        daily_requirement = base_water_need * et_factor * stage_multiplier
        
        return {
            'daily_requirement_mm': round(daily_requirement, 2),
            'weekly_requirement_mm': round(daily_requirement * 7, 2),
            'et_factor': round(et_factor, 2),
            'stage_multiplier': stage_multiplier
        }
    
    def analyze_nutrient_balance(self, soil_data: Dict, crop_requirements: Dict) -> Dict:
        """Analyze nutrient balance and deficiencies"""
        analysis = {
            'deficiencies': [],
            'excesses': [],
            'recommendations': []
        }
        
        # Check NPK levels
        nutrients = ['nitrogen', 'phosphorus', 'potassium']
        
        for nutrient in nutrients:
            current_level = soil_data.get(nutrient, 0)
            required_level = crop_requirements.get(nutrient, 0)
            
            deficit_threshold = required_level * 0.8  # 80% of required
            excess_threshold = required_level * 1.5   # 150% of required
            
            if current_level < deficit_threshold:
                deficit = required_level - current_level
                analysis['deficiencies'].append({
                    'nutrient': nutrient.title(),
                    'current': current_level,
                    'required': required_level,
                    'deficit': deficit,
                    'severity': 'High' if current_level < required_level * 0.5 else 'Medium'
                })
                
                # Add recommendations
                if nutrient == 'nitrogen':
                    analysis['recommendations'].append("Apply urea or ammonium sulfate")
                elif nutrient == 'phosphorus':
                    analysis['recommendations'].append("Apply DAP or SSP fertilizer")
                else:  # potassium
                    analysis['recommendations'].append("Apply MOP or SOP fertilizer")
            
            elif current_level > excess_threshold:
                excess = current_level - required_level
                analysis['excesses'].append({
                    'nutrient': nutrient.title(),
                    'current': current_level,
                    'required': required_level,
                    'excess': excess
                })
        
        return analysis
    
    def calculate_sustainability_metrics(self, farming_practices: Dict) -> Dict:
        """Calculate sustainability metrics"""
        metrics = {}
        
        # Water efficiency
        irrigation_method = farming_practices.get('irrigation_method', 'flood')
        efficiency_map = {
            'drip': 90,
            'sprinkler': 75,
            'furrow': 60,
            'flood': 45
        }
        metrics['water_efficiency'] = efficiency_map.get(irrigation_method, 45)
        
        # Soil health score
        organic_practices = farming_practices.get('organic_practices', [])
        soil_score = 50  # Base score
        
        if 'cover_crops' in organic_practices:
            soil_score += 10
        if 'crop_rotation' in organic_practices:
            soil_score += 15
        if 'composting' in organic_practices:
            soil_score += 10
        if 'minimal_tillage' in organic_practices:
            soil_score += 15
        
        metrics['soil_health_score'] = min(100, soil_score)
        
        # Carbon footprint estimate
        fertilizer_usage = farming_practices.get('synthetic_fertilizer_kg', 0)
        fuel_usage = farming_practices.get('fuel_liters', 0)
        
        # Simple carbon footprint calculation (kg CO2 equivalent)
        carbon_footprint = (fertilizer_usage * 5.5) + (fuel_usage * 2.7)
        metrics['carbon_footprint_kg'] = round(carbon_footprint, 2)
        
        # Biodiversity index
        crop_diversity = farming_practices.get('crop_varieties', 1)
        biodiversity_practices = farming_practices.get('biodiversity_practices', [])
        
        biodiversity_score = min(100, crop_diversity * 10 + len(biodiversity_practices) * 5)
        metrics['biodiversity_index'] = biodiversity_score
        
        return metrics
    
    def export_recommendations(self, recommendations: Dict, format_type: str = 'json') -> str:
        """Export recommendations in specified format"""
        if format_type.lower() == 'json':
            return json.dumps(recommendations, indent=2, ensure_ascii=False)
        elif format_type.lower() == 'csv':
            # Convert to DataFrame and then CSV
            df = pd.json_normalize(recommendations)
            return df.to_csv(index=False)
        else:
            return str(recommendations)
    
    def validate_coordinates(self, latitude: float, longitude: float) -> Tuple[bool, str]:
        """Validate geographical coordinates"""
        if not (-90 <= latitude <= 90):
            return False, "Latitude must be between -90 and 90 degrees"
        
        if not (-180 <= longitude <= 180):
            return False, "Longitude must be between -180 and 180 degrees"
        
        return True, "Valid coordinates"
    
    def calculate_distance(self, lat1: float, lon1: float, 
                          lat2: float, lon2: float) -> float:
        """Calculate distance between two points using Haversine formula"""
        # Convert latitude and longitude to radians
        lat1, lon1, lat2, lon2 = map(np.radians, [lat1, lon1, lat2, lon2])
        
        # Haversine formula
        dlat = lat2 - lat1
        dlon = lon2 - lon1
        a = np.sin(dlat/2)**2 + np.cos(lat1) * np.cos(lat2) * np.sin(dlon/2)**2
        c = 2 * np.arcsin(np.sqrt(a))
        
        # Earth's radius in kilometers
        r = 6371
        
        return c * r
    
    def process_satellite_indices(self, ndvi: float, evi: float, ndwi: float) -> Dict:
        """Process and interpret satellite vegetation indices"""
        results = {}
        
        # NDVI interpretation
        if ndvi > 0.7:
            results['vegetation_vigor'] = 'Excellent'
        elif ndvi > 0.5:
            results['vegetation_vigor'] = 'Good'
        elif ndvi > 0.3:
            results['vegetation_vigor'] = 'Moderate'
        elif ndvi > 0.1:
            results['vegetation_vigor'] = 'Poor'
        else:
            results['vegetation_vigor'] = 'Very Poor'
        
        # EVI interpretation
        results['enhanced_vegetation_index'] = evi
        
        # NDWI interpretation (water stress)
        if ndwi > 0.3:
            results['water_stress'] = 'None'
        elif ndwi > 0.1:
            results['water_stress'] = 'Mild'
        elif ndwi > -0.1:
            results['water_stress'] = 'Moderate'
        else:
            results['water_stress'] = 'Severe'
        
        # Overall plant health score
        health_score = (ndvi * 40) + (evi * 30) + ((ndwi + 1) * 15) + 15
        results['plant_health_score'] = max(0, min(100, health_score))
        
        return results

# Create global data processor instance
data_processor = DataProcessor()

# Utility functions for easy access
def load_disease_treatments():
    """Load disease treatments database"""
    return data_processor.load_disease_treatments()

def load_crop_data():
    """Load crop data database"""
    return data_processor.load_crop_data()

def validate_image(uploaded_file):
    """Validate uploaded image file"""
    return data_processor.validate_image_upload(uploaded_file)

def process_soil_analysis(soil_data):
    """Process soil analysis data"""
    return data_processor.preprocess_soil_data(soil_data)

def process_weather(weather_data):
    """Process weather data"""
    return data_processor.process_weather_data(weather_data)

def calculate_water_needs(crop_type, growth_stage, weather_data):
    """Calculate crop water requirements"""
    return data_processor.calculate_water_requirements(crop_type, growth_stage, weather_data)

def analyze_nutrients(soil_data, crop_requirements):
    """Analyze nutrient balance"""
    return data_processor.analyze_nutrient_balance(soil_data, crop_requirements)

def calculate_sustainability(farming_practices):
    """Calculate sustainability metrics"""
    return data_processor.calculate_sustainability_metrics(farming_practices)
