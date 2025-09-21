import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
import plotly.graph_objects as go
import plotly.express as px

def show():
    st.header("📈 Yield Forecasting")
    st.markdown("Predict crop yields using advanced regression models")
    
    # Input parameters
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 🌾 Crop Details")
        crop_type = st.selectbox(
            "Crop Type:",
            ["Wheat", "Rice", "Corn", "Soybean", "Cotton", "Tomato", "Potato"]
        )
        
        area_hectares = st.number_input(
            "Cultivated Area (hectares):",
            min_value=0.1, max_value=10000.0, value=5.0, step=0.1
        )
        
        seed_variety = st.selectbox(
            "Seed Variety:",
            ["Traditional", "Hybrid", "GMO", "Organic Certified"]
        )
        
        planting_density = st.slider(
            "Planting Density (plants/m²):",
            1, 50, 10
        )
    
    with col2:
        st.markdown("### 🌱 Growing Conditions")
        soil_fertility = st.slider("Soil Fertility Score:", 1, 10, 7)
        irrigation_type = st.selectbox(
            "Irrigation Method:",
            ["Rainfed", "Drip Irrigation", "Sprinkler", "Flood Irrigation"]
        )
        
        fertilizer_usage = st.slider(
            "Fertilizer Usage (kg/hectare):",
            0, 500, 150
        )
        
        pest_control = st.slider("Pest Control Effectiveness:", 1, 10, 8)
    
    # Environmental factors
    st.markdown("### 🌤️ Environmental Factors")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        avg_temp = st.number_input("Avg Temperature (°C):", 5, 45, 25)
    with col2:
        total_rainfall = st.number_input("Total Rainfall (mm):", 200, 2000, 800)
    with col3:
        humidity = st.number_input("Avg Humidity (%):", 30, 95, 65)
    with col4:
        sunlight_hours = st.number_input("Daily Sunlight (hrs):", 4, 16, 8)
    
    # Advanced parameters
    with st.expander("🔬 Advanced Parameters"):
        col1, col2 = st.columns(2)
        
        with col1:
            soil_ph = st.slider("Soil pH:", 4.0, 9.0, 6.5, 0.1)
            organic_matter = st.slider("Organic Matter (%):", 0.5, 8.0, 3.0, 0.1)
            nitrogen_content = st.slider("Nitrogen Content (ppm):", 10, 200, 80)
        
        with col2:
            phosphorus_content = st.slider("Phosphorus Content (ppm):", 5, 100, 30)
            potassium_content = st.slider("Potassium Content (ppm):", 50, 400, 150)
            water_retention = st.slider("Water Retention Capacity:", 1, 10, 6)
    
    if st.button("🎯 Forecast Yield", type="primary"):
        with st.spinner("Running yield prediction models..."):
            prediction = forecast_yield(
                crop_type, area_hectares, seed_variety, planting_density,
                soil_fertility, irrigation_type, fertilizer_usage, pest_control,
                avg_temp, total_rainfall, humidity, sunlight_hours,
                soil_ph, organic_matter, nitrogen_content, phosphorus_content,
                potassium_content, water_retention
            )
            
            st.success("Yield forecast completed!")
            
            # Main results
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric(
                    "Predicted Yield",
                    f"{prediction['yield_per_hectare']:.2f} tons/ha",
                    f"{prediction['confidence_interval'][0]:.1f} - {prediction['confidence_interval'][1]:.1f}"
                )
            
            with col2:
                st.metric(
                    "Total Production",
                    f"{prediction['total_yield']:.2f} tons",
                    f"From {area_hectares} hectares"
                )
            
            with col3:
                reliability = "High" if prediction['model_confidence'] > 85 else "Medium" if prediction['model_confidence'] > 70 else "Low"
                st.metric(
                    "Prediction Reliability",
                    reliability,
                    f"{prediction['model_confidence']:.1f}% confidence"
                )
            
            # Yield comparison chart
            st.markdown("### 📊 Yield Comparison")
            
            fig = create_yield_comparison_chart(crop_type, prediction['yield_per_hectare'])
            st.plotly_chart(fig, use_container_width=True)
            
            # Factor importance
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("### 🎯 Key Yield Factors")
                factors = prediction['factor_importance']
                
                for factor, importance in factors.items():
                    st.write(f"**{factor}:** {importance:.1f}% impact")
                    st.progress(importance / 100)
            
            with col2:
                st.markdown("### 🔍 Recommendations")
                for rec in prediction['recommendations']:
                    st.write(f"• {rec}")
            
            # Scenario analysis
            st.markdown("### 🌦️ Weather Scenario Analysis")
            scenario_data = prediction['scenarios']
            
            scenarios_df = pd.DataFrame([
                {"Scenario": "Optimal Weather", "Yield": scenario_data['optimal']},
                {"Scenario": "Current Prediction", "Yield": prediction['yield_per_hectare']},
                {"Scenario": "Drought Conditions", "Yield": scenario_data['drought']},
                {"Scenario": "Excessive Rain", "Yield": scenario_data['flood']}
            ])
            
            fig_scenarios = px.bar(
                scenarios_df, 
                x="Scenario", 
                y="Yield",
                title="Yield Under Different Weather Scenarios",
                color="Yield",
                color_continuous_scale="RdYlGn"
            )
            st.plotly_chart(fig_scenarios, use_container_width=True)

def forecast_yield(crop_type, area_hectares, seed_variety, planting_density,
                  soil_fertility, irrigation_type, fertilizer_usage, pest_control,
                  avg_temp, total_rainfall, humidity, sunlight_hours,
                  soil_ph, organic_matter, nitrogen_content, phosphorus_content,
                  potassium_content, water_retention):
    """Forecast crop yield using machine learning model"""
    
    # Create feature vector
    features = create_feature_vector(
        crop_type, seed_variety, planting_density, soil_fertility,
        irrigation_type, fertilizer_usage, pest_control, avg_temp,
        total_rainfall, humidity, sunlight_hours, soil_ph, organic_matter,
        nitrogen_content, phosphorus_content, potassium_content, water_retention
    )
    
    # Load or train model (simplified for demo)
    model = train_yield_model()
    
    # Make prediction
    yield_per_hectare = model.predict([features])[0]
    total_yield = yield_per_hectare * area_hectares
    
    # Calculate confidence interval (simplified)
    model_confidence = calculate_model_confidence(features)
    confidence_range = yield_per_hectare * 0.15  # ±15% range
    confidence_interval = [
        yield_per_hectare - confidence_range,
        yield_per_hectare + confidence_range
    ]
    
    # Calculate factor importance
    factor_importance = calculate_factor_importance(features)
    
    # Generate recommendations
    recommendations = generate_yield_recommendations(
        features, yield_per_hectare, crop_type
    )
    
    # Scenario analysis
    scenarios = {
        'optimal': yield_per_hectare * 1.25,
        'drought': yield_per_hectare * 0.7,
        'flood': yield_per_hectare * 0.8
    }
    
    return {
        'yield_per_hectare': yield_per_hectare,
        'total_yield': total_yield,
        'model_confidence': model_confidence,
        'confidence_interval': confidence_interval,
        'factor_importance': factor_importance,
        'recommendations': recommendations,
        'scenarios': scenarios
    }

def create_feature_vector(crop_type, seed_variety, planting_density, soil_fertility,
                         irrigation_type, fertilizer_usage, pest_control, avg_temp,
                         total_rainfall, humidity, sunlight_hours, soil_ph, organic_matter,
                         nitrogen_content, phosphorus_content, potassium_content, water_retention):
    """Create numerical feature vector from input parameters"""
    
    # Encode categorical variables
    crop_encoding = {
        "Wheat": 1, "Rice": 2, "Corn": 3, "Soybean": 4,
        "Cotton": 5, "Tomato": 6, "Potato": 7
    }
    
    variety_encoding = {
        "Traditional": 1, "Hybrid": 2, "GMO": 3, "Organic Certified": 4
    }
    
    irrigation_encoding = {
        "Rainfed": 1, "Drip Irrigation": 2, "Sprinkler": 3, "Flood Irrigation": 4
    }
    
    features = [
        crop_encoding.get(crop_type, 1),
        variety_encoding.get(seed_variety, 1),
        planting_density,
        soil_fertility,
        irrigation_encoding.get(irrigation_type, 1),
        fertilizer_usage,
        pest_control,
        avg_temp,
        total_rainfall,
        humidity,
        sunlight_hours,
        soil_ph,
        organic_matter,
        nitrogen_content,
        phosphorus_content,
        potassium_content,
        water_retention
    ]
    
    return features

def train_yield_model():
    """Train a simple yield prediction model"""
    
    # Generate synthetic training data
    np.random.seed(42)
    n_samples = 1000
    
    # Create random features
    X = np.random.rand(n_samples, 17)
    
    # Create realistic yield based on features with some noise
    y = (
        X[:, 2] * 2 +  # planting density
        X[:, 3] * 3 +  # soil fertility
        X[:, 5] * 1.5 +  # fertilizer usage
        X[:, 6] * 2 +  # pest control
        X[:, 7] * 1.2 +  # temperature
        X[:, 8] * 2.5 +  # rainfall
        X[:, 9] * 1.1 +  # humidity
        np.random.normal(0, 0.5, n_samples)  # noise
    ) * 2 + 5  # Scale to realistic yield range
    
    # Ensure positive yields
    y = np.maximum(y, 0.5)
    
    # Train model
    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X, y)
    
    return model

def calculate_model_confidence(features):
    """Calculate prediction confidence based on input features"""
    
    # Simplified confidence calculation
    # In reality, this would be based on model validation metrics
    
    confidence = 85  # Base confidence
    
    # Adjust based on extreme values
    if features[7] > 40 or features[7] < 10:  # Extreme temperatures
        confidence -= 10
    
    if features[8] < 300 or features[8] > 1500:  # Extreme rainfall
        confidence -= 8
    
    if features[11] < 5.5 or features[11] > 8:  # Extreme pH
        confidence -= 5
    
    return max(60, confidence)  # Minimum 60% confidence

def calculate_factor_importance(features):
    """Calculate importance of different factors for yield"""
    
    # Simplified factor importance (in reality, would come from model)
    return {
        "Soil Fertility": 25.3,
        "Rainfall": 22.1,
        "Temperature": 18.7,
        "Fertilizer Usage": 15.2,
        "Pest Control": 12.4,
        "Irrigation Method": 6.3
    }

def generate_yield_recommendations(features, predicted_yield, crop_type):
    """Generate recommendations to improve yield"""
    
    recommendations = []
    
    # Soil fertility
    if features[3] < 7:  # soil fertility
        recommendations.append("Improve soil fertility through organic matter addition")
    
    # Fertilizer usage
    if features[5] < 100:  # low fertilizer
        recommendations.append("Consider increasing fertilizer application")
    elif features[5] > 300:  # high fertilizer
        recommendations.append("Optimize fertilizer usage to prevent over-application")
    
    # Pest control
    if features[6] < 7:  # poor pest control
        recommendations.append("Implement integrated pest management strategies")
    
    # Temperature
    if features[7] > 35:  # high temperature
        recommendations.append("Consider heat stress mitigation techniques")
    elif features[7] < 15:  # low temperature
        recommendations.append("Protect crops from cold stress")
    
    # Rainfall
    if features[8] < 500:  # low rainfall
        recommendations.append("Increase irrigation frequency during dry periods")
    elif features[8] > 1200:  # high rainfall
        recommendations.append("Ensure proper drainage to prevent waterlogging")
    
    # pH
    if features[11] < 6.0:  # acidic soil
        recommendations.append("Apply lime to increase soil pH")
    elif features[11] > 7.5:  # alkaline soil
        recommendations.append("Apply sulfur to reduce soil pH")
    
    # Default recommendation
    if not recommendations:
        recommendations.append("Continue current management practices")
    
    return recommendations

def create_yield_comparison_chart(crop_type, predicted_yield):
    """Create yield comparison chart"""
    
    # Typical yield ranges for different crops (tons/hectare)
    typical_yields = {
        "Wheat": {"low": 2.5, "average": 4.0, "high": 6.5},
        "Rice": {"low": 3.0, "average": 5.5, "high": 8.0},
        "Corn": {"low": 4.0, "average": 7.5, "high": 12.0},
        "Soybean": {"low": 1.5, "average": 2.8, "high": 4.5},
        "Cotton": {"low": 0.8, "average": 1.5, "high": 2.5},
        "Tomato": {"low": 25, "average": 45, "high": 70},
        "Potato": {"low": 15, "average": 25, "high": 40}
    }
    
    crop_data = typical_yields.get(crop_type, typical_yields["Wheat"])
    
    categories = ['Low Yield', 'Average Yield', 'High Yield', 'Your Prediction']
    values = [crop_data['low'], crop_data['average'], crop_data['high'], predicted_yield]
    colors = ['red', 'orange', 'green', 'blue']
    
    fig = go.Figure(data=[
        go.Bar(
            x=categories,
            y=values,
            marker_color=colors,
            text=[f"{v:.1f}" for v in values],
            textposition='auto'
        )
    ])
    
    fig.update_layout(
        title=f"{crop_type} Yield Comparison (tons/hectare)",
        xaxis_title="Yield Category",
        yaxis_title="Yield (tons/hectare)",
        showlegend=False
    )
    
    return fig
