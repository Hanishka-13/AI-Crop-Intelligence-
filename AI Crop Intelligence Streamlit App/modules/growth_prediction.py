import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime, timedelta

def show():
    st.header("🌱 Growth Stage Prediction")
    st.markdown("Predict crop growth stages using soil, weather, and satellite data")
    
    # Input parameters
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 🌾 Crop Information")
        crop_type = st.selectbox(
            "Crop Type:",
            ["Tomato", "Potato", "Corn", "Rice", "Wheat", "Cotton", "Soybean"]
        )
        
        planting_date = st.date_input(
            "Planting Date:",
            value=datetime.now() - timedelta(days=30)
        )
        
        variety = st.selectbox(
            "Crop Variety:",
            ["Early Season", "Mid Season", "Late Season", "Hybrid"]
        )
    
    with col2:
        st.markdown("### 🌍 Environmental Data")
        soil_type = st.selectbox(
            "Soil Type:",
            ["Loamy", "Clay", "Sandy", "Silty", "Rocky"]
        )
        
        soil_ph = st.slider("Soil pH:", 4.0, 9.0, 6.5, 0.1)
        soil_moisture = st.slider("Soil Moisture (%):", 0, 100, 45)
    
    # Weather data
    st.markdown("### 🌤️ Weather Conditions")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        avg_temp = st.number_input("Average Temperature (°C):", 0, 45, 25)
    with col2:
        rainfall = st.number_input("Rainfall (mm/week):", 0, 200, 25)
    with col3:
        sunlight_hours = st.number_input("Sunlight Hours/Day:", 0, 16, 8)
    
    # Satellite indices
    st.markdown("### 🛰️ Satellite Indices")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        ndvi = st.slider("NDVI:", -1.0, 1.0, 0.7, 0.01)
    with col2:
        evi = st.slider("EVI:", -1.0, 1.0, 0.5, 0.01)
    with col3:
        ndwi = st.slider("NDWI:", -1.0, 1.0, 0.3, 0.01)
    
    if st.button("🔮 Predict Growth Stage", type="primary"):
        with st.spinner("Analyzing growth parameters..."):
            prediction = predict_growth_stage(
                crop_type, planting_date, variety, soil_type, soil_ph, 
                soil_moisture, avg_temp, rainfall, sunlight_hours, ndvi, evi, ndwi
            )
            
            st.success("Growth stage prediction complete!")
            
            # Display results
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("### 📊 Current Growth Stage")
                stage = prediction['current_stage']
                progress = prediction['stage_progress']
                
                st.metric("Growth Stage", stage, f"{progress:.1f}% complete")
                
                # Progress bar
                st.progress(progress / 100)
                
                # Stage details
                st.markdown("### 📝 Stage Characteristics")
                for char in prediction['characteristics']:
                    st.write(f"• {char}")
            
            with col2:
                st.markdown("### 📈 Growth Timeline")
                
                # Create timeline chart
                stages = prediction['timeline']
                fig, ax = plt.subplots(figsize=(10, 6))
                
                dates = [stage['date'] for stage in stages]
                stage_names = [stage['stage'] for stage in stages]
                
                ax.plot(dates, range(len(stage_names)), 'bo-', linewidth=2, markersize=8)
                ax.set_yticks(range(len(stage_names)))
                ax.set_yticklabels(stage_names)
                ax.set_xlabel('Date')
                ax.set_title('Predicted Growth Timeline')
                ax.grid(True, alpha=0.3)
                
                # Highlight current stage
                current_index = next((i for i, stage in enumerate(stages) 
                                    if stage['stage'] == prediction['current_stage']), 0)
                ax.plot(dates[current_index], current_index, 'ro', markersize=12)
                
                plt.xticks(rotation=45)
                plt.tight_layout()
                st.pyplot(fig)
            
            # Recommendations
            st.markdown("### 💡 Stage-Specific Recommendations")
            for rec in prediction['recommendations']:
                st.write(f"• {rec}")
            
            # Environmental impact
            st.markdown("### 🌡️ Environmental Impact Analysis")
            col1, col2, col3 = st.columns(3)
            
            with col1:
                temp_impact = "Optimal" if 20 <= avg_temp <= 30 else "Suboptimal"
                st.metric("Temperature Impact", temp_impact)
            
            with col2:
                moisture_impact = "Good" if 40 <= soil_moisture <= 60 else "Monitor"
                st.metric("Moisture Level", moisture_impact)
            
            with col3:
                health_score = int((ndvi + 1) * 50)  # Convert NDVI to 0-100 scale
                st.metric("Plant Health Score", f"{health_score}/100")

def predict_growth_stage(crop_type, planting_date, variety, soil_type, soil_ph, 
                        soil_moisture, avg_temp, rainfall, sunlight_hours, ndvi, evi, ndwi):
    """Predict crop growth stage based on input parameters"""
    
    # Calculate days since planting
    days_since_planting = (datetime.now().date() - planting_date).days
    
    # Define growth stages for different crops
    crop_stages = {
        "Tomato": [
            {"stage": "Germination", "duration": 7, "description": "Seed sprouting"},
            {"stage": "Seedling", "duration": 14, "description": "First true leaves"},
            {"stage": "Vegetative", "duration": 28, "description": "Rapid leaf growth"},
            {"stage": "Flowering", "duration": 21, "description": "Flower formation"},
            {"stage": "Fruit Set", "duration": 14, "description": "Small fruits forming"},
            {"stage": "Fruit Development", "duration": 35, "description": "Fruits growing"},
            {"stage": "Maturity", "duration": 14, "description": "Ready for harvest"}
        ],
        "Rice": [
            {"stage": "Germination", "duration": 10, "description": "Seed sprouting"},
            {"stage": "Seedling", "duration": 21, "description": "Tillering begins"},
            {"stage": "Tillering", "duration": 35, "description": "Multiple shoots"},
            {"stage": "Stem Elongation", "duration": 28, "description": "Height increase"},
            {"stage": "Booting", "duration": 14, "description": "Panicle formation"},
            {"stage": "Flowering", "duration": 7, "description": "Pollination"},
            {"stage": "Grain Filling", "duration": 28, "description": "Grain development"},
            {"stage": "Maturity", "duration": 14, "description": "Ready for harvest"}
        ]
    }
    
    # Default to tomato if crop not found
    stages = crop_stages.get(crop_type, crop_stages["Tomato"])
    
    # Calculate cumulative days for each stage
    cumulative_days = 0
    current_stage = stages[0]["stage"]
    stage_progress = 0
    
    for i, stage in enumerate(stages):
        if days_since_planting <= cumulative_days + stage["duration"]:
            current_stage = stage["stage"]
            stage_progress = ((days_since_planting - cumulative_days) / stage["duration"]) * 100
            stage_progress = min(100, max(0, stage_progress))
            break
        cumulative_days += stage["duration"]
    
    # Generate timeline with actual dates
    timeline = []
    current_date = planting_date
    for stage in stages:
        timeline.append({
            "stage": stage["stage"],
            "date": current_date,
            "description": stage["description"]
        })
        current_date += timedelta(days=stage["duration"])
    
    # Generate characteristics based on current stage
    characteristics = get_stage_characteristics(current_stage, ndvi, evi, ndwi)
    
    # Generate recommendations
    recommendations = get_stage_recommendations(current_stage, soil_moisture, avg_temp, rainfall)
    
    return {
        "current_stage": current_stage,
        "stage_progress": stage_progress,
        "characteristics": characteristics,
        "timeline": timeline,
        "recommendations": recommendations,
        "days_since_planting": days_since_planting
    }

def get_stage_characteristics(stage, ndvi, evi, ndwi):
    """Get characteristics for the current growth stage"""
    
    characteristics_map = {
        "Germination": [
            "Seeds are sprouting and emerging from soil",
            "Root system is establishing",
            "First cotyledon leaves visible",
            "Plant is most vulnerable to environmental stress"
        ],
        "Seedling": [
            "First true leaves are developing",
            "Root system expanding rapidly",
            "Plant establishing photosynthetic capacity",
            "Rapid cell division and growth"
        ],
        "Vegetative": [
            "Extensive leaf and stem growth",
            "Maximum photosynthetic activity",
            "Root system fully established",
            "Plant accumulating biomass rapidly"
        ],
        "Flowering": [
            "Reproductive organs developing",
            "Energy diverted from vegetative to reproductive growth",
            "Critical period for pollination",
            "Environmental conditions crucial for yield"
        ],
        "Fruit Set": [
            "Small fruits beginning to form",
            "High nutrient demand period",
            "Fruit number being determined",
            "Continued flower production"
        ],
        "Fruit Development": [
            "Fruits rapidly increasing in size",
            "Maximum water and nutrient uptake",
            "Sugar and nutrient accumulation in fruits",
            "Plant reaching peak biomass"
        ],
        "Maturity": [
            "Fruits reaching full size and ripeness",
            "Nutrient translocation to fruits",
            "Plant beginning senescence",
            "Optimal harvest window approaching"
        ]
    }
    
    base_characteristics = characteristics_map.get(stage, ["Stage-specific information not available"])
    
    # Add satellite-based observations
    if ndvi > 0.6:
        base_characteristics.append("High vegetation vigor detected via satellite")
    elif ndvi < 0.3:
        base_characteristics.append("Low vegetation vigor - possible stress detected")
    
    if ndwi > 0.2:
        base_characteristics.append("Adequate plant water content")
    elif ndwi < 0:
        base_characteristics.append("Plant water stress indicators present")
    
    return base_characteristics

def get_stage_recommendations(stage, soil_moisture, avg_temp, rainfall):
    """Get recommendations for the current growth stage"""
    
    recommendations_map = {
        "Germination": [
            "Maintain consistent soil moisture (not waterlogged)",
            "Ensure optimal soil temperature (18-24°C)",
            "Protect from extreme weather conditions",
            "Monitor for pest and disease issues"
        ],
        "Seedling": [
            "Provide adequate but not excessive water",
            "Begin light fertilization program",
            "Ensure good air circulation",
            "Monitor for early pest problems"
        ],
        "Vegetative": [
            "Increase nitrogen fertilization",
            "Ensure consistent water supply",
            "Provide support structures if needed",
            "Monitor and control weeds"
        ],
        "Flowering": [
            "Maintain consistent moisture levels",
            "Reduce nitrogen, increase phosphorus and potassium",
            "Ensure good pollinator access",
            "Monitor for flower drop due to stress"
        ],
        "Fruit Set": [
            "Maintain consistent soil moisture",
            "Apply balanced fertilizer with micronutrients",
            "Provide plant support for heavy fruiting",
            "Monitor for fruit drop"
        ],
        "Fruit Development": [
            "Increase irrigation frequency",
            "Apply potassium-rich fertilizer",
            "Monitor fruit development rate",
            "Prepare for harvest logistics"
        ],
        "Maturity": [
            "Reduce irrigation as harvest approaches",
            "Monitor fruit ripeness indicators",
            "Prepare harvesting equipment",
            "Plan post-harvest handling"
        ]
    }
    
    base_recommendations = recommendations_map.get(stage, ["Continue monitoring plant health"])
    
    # Add environment-specific recommendations
    if soil_moisture < 30:
        base_recommendations.append("⚠️ Increase irrigation - soil moisture is low")
    elif soil_moisture > 70:
        base_recommendations.append("⚠️ Reduce irrigation - risk of waterlogging")
    
    if avg_temp > 35:
        base_recommendations.append("🌡️ Provide shade protection during peak heat")
    elif avg_temp < 15:
        base_recommendations.append("🌡️ Consider protection from cold temperatures")
    
    if rainfall > 50:
        base_recommendations.append("☔ Ensure proper drainage after heavy rainfall")
    
    return base_recommendations
