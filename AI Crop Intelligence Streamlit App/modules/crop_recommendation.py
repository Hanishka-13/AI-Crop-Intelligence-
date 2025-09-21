import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import json
import os

def show():
    import time
    st.write("Debug: Entered crop_recommendation.show()")
    start_time = time.time()
    st.header("🌾 Crop Demand & Seasonal Recommendation")
    st.markdown("Get recommendations for the best crop to cultivate based on location, season, soil, and market demand")
    st.write(f"Debug: Time elapsed since start: {time.time() - start_time:.2f} seconds")
    
    # Load geo-location data
    states_data = load_states_data()
    agro_zones_data = load_agro_climatic_zones()
    
    # Location and timing
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 📍 Location Details")
        
        # State selection with all Indian states
        state_names = [state['name'] for state in states_data['states']]
        state = st.selectbox("State:", state_names)
        
        # District selection based on chosen state
        selected_state = next((s for s in states_data['states'] if s['name'] == state), None)
        if selected_state:
            district = st.selectbox("District:", selected_state['districts'])
        else:
            district = st.selectbox("District:", ["Select a state first"])
        
        # Auto-detect agro-climatic zone based on state
        if selected_state:
            agro_climatic_zone = st.selectbox(
                "Agro-climatic Zone:",
                ["Semi-Arid", "Sub-humid", "Humid", "Arid", "Coastal", "Hill Zone"],
                index=get_zone_index(selected_state['agro_climatic_zone'])
            )
            
            # Display state climate information
            with st.expander("🌤️ State Climate Info"):
                st.write(f"**Average Rainfall:** {selected_state['avg_rainfall']} mm")
                st.write(f"**Average Temperature:** {selected_state['avg_temperature']}°C")
                st.write(f"**Latitude:** {selected_state['latitude']}°")
                st.write(f"**Longitude:** {selected_state['longitude']}°")
        else:
            agro_climatic_zone = st.selectbox(
                "Agro-climatic Zone:",
                ["Semi-Arid", "Sub-humid", "Humid", "Arid", "Coastal", "Hill Zone"]
            )
    
    with col2:
        st.markdown("### 📅 Timing")
        current_season = st.selectbox(
            "Current Season:",
            ["Kharif (Jun-Oct)", "Rabi (Nov-Mar)", "Zaid (Apr-Jun)"]
        )
        
        planning_season = st.selectbox(
            "Planning for Season:",
            ["Next Kharif", "Next Rabi", "Next Zaid", "Current Season"]
        )
        
        planting_date = st.date_input(
            "Expected Planting Date:",
            value=datetime.now() + timedelta(days=30)
        )
    
    # Soil and farm details
    st.markdown("### 🌱 Soil & Farm Information")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        soil_type = st.selectbox(
            "Soil Type:",
            ["Alluvial", "Black Cotton", "Red Laterite", "Sandy", "Clay", "Loamy"]
        )
        
        soil_ph = st.slider("Soil pH:", 4.0, 9.0, 6.5, 0.1)
        soil_depth = st.selectbox("Soil Depth:", ["Shallow (<30cm)", "Medium (30-90cm)", "Deep (>90cm)"])
    
    with col2:
        farm_size = st.number_input(
            "Farm Size (hectares):",
            min_value=0.1, max_value=1000.0, value=2.0, step=0.1
        )
        
        irrigation_source = st.selectbox(
            "Irrigation Source:",
            ["Rainfed", "Tube well", "Canal", "River", "Pond", "Mixed Sources"]
        )
        
        water_availability = st.selectbox(
            "Water Availability:",
            ["Abundant", "Adequate", "Limited", "Scarce"]
        )
    
    with col3:
        farming_experience = st.selectbox(
            "Farming Experience:",
            ["Beginner (0-2 years)", "Intermediate (2-10 years)", "Expert (10+ years)"]
        )
        
        investment_capacity = st.selectbox(
            "Investment Capacity:",
            ["Low (₹10,000-50,000)", "Medium (₹50,000-2,00,000)", "High (₹2,00,000+)"]
        )
        
        risk_tolerance = st.selectbox(
            "Risk Tolerance:",
            ["Conservative", "Moderate", "Aggressive"]
        )
    
    # Market preferences
    with st.expander("💰 Market Preferences"):
        col1, col2 = st.columns(2)
        
        with col1:
            market_focus = st.selectbox(
                "Market Focus:",
                ["Local Market", "Regional Market", "National Market", "Export Market"]
            )
            
            price_preference = st.selectbox(
                "Price Preference:",
                ["Stable Prices", "High Profit Potential", "Quick Returns"]
            )
        
        with col2:
            crop_category = st.multiselect(
                "Interested Crop Categories:",
                ["Food Grains", "Cash Crops", "Vegetables", "Fruits", "Spices", "Oilseeds"],
                default=["Food Grains", "Vegetables"]
            )
            
            value_addition = st.checkbox("Interest in Value Addition", value=False)
    
    # Environmental factors
    with st.expander("🌤️ Environmental Factors"):
        col1, col2, col3 = st.columns(3)
        
        with col1:
            annual_rainfall = st.number_input("Annual Rainfall (mm):", 200, 3000, 800)
            avg_temperature = st.number_input("Average Temperature (°C):", 15, 45, 25)
        
        with col2:
            humidity_level = st.number_input("Humidity Level (%):", 30, 95, 65)
            frost_occurrence = st.selectbox("Frost Occurrence:", ["Never", "Rare", "Occasional", "Frequent"])
        
        with col3:
            wind_speed = st.number_input("Wind Speed (km/h):", 5, 50, 15)
            natural_disasters = st.multiselect(
                "Common Natural Disasters:",
                ["Drought", "Flood", "Hail", "Cyclone", "Pest Outbreaks"]
            )
    
    if st.button("🎯 Get Crop Recommendations", type="primary"):
        with st.spinner("Analyzing conditions and generating recommendations..."):
            recommendations = generate_crop_recommendations(
                state, district, agro_climatic_zone, current_season, planning_season,
                soil_type, soil_ph, soil_depth, farm_size, irrigation_source,
                water_availability, farming_experience, investment_capacity,
                risk_tolerance, market_focus, price_preference, crop_category,
                value_addition, annual_rainfall, avg_temperature, humidity_level,
                frost_occurrence, wind_speed, natural_disasters, planting_date
            )
            
            st.success("Crop recommendations generated successfully!")
            
            # Top recommendations
            st.markdown("### 🏆 Top Crop Recommendations")
            
            top_crops = recommendations['top_recommendations']
            
            for i, crop in enumerate(top_crops[:3], 1):
                with st.expander(f"#{i} {crop['name']} - Score: {crop['score']}/100"):
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.markdown("#### 📊 Crop Details")
                        st.write(f"**Category:** {crop['category']}")
                        st.write(f"**Growing Period:** {crop['growing_period']} days")
                        st.write(f"**Expected Yield:** {crop['yield']} tons/hectare")
                        st.write(f"**Investment Required:** ₹{crop['investment']:,}")
                        
                        st.markdown("#### 🎯 Suitability Factors")
                        for factor, rating in crop['suitability'].items():
                            st.write(f"• {factor}: {rating}")
                    
                    with col2:
                        st.markdown("#### 💰 Profitability Analysis")
                        st.metric("Expected Revenue", f"₹{crop['revenue']:,}/hectare")
                        st.metric("Expected Profit", f"₹{crop['profit']:,}/hectare", f"{crop['profit_margin']:.1f}%")
                        st.metric("ROI", f"{crop['roi']:.1f}%")
                        
                        st.markdown("#### 📈 Market Outlook")
                        st.write(f"**Current Price:** ₹{crop['current_price']}/kg")
                        st.write(f"**Price Trend:** {crop['price_trend']}")
                        st.write(f"**Demand Level:** {crop['demand_level']}")
                        st.write(f"**Competition:** {crop['competition']}")
            
            # Comparison chart
            st.markdown("### 📊 Recommendation Comparison")
            
            comparison_data = []
            for crop in top_crops[:5]:
                comparison_data.append({
                    "Crop": crop['name'],
                    "Overall Score": crop['score'],
                    "Profit Potential": crop['profit_score'],
                    "Climate Suitability": crop['climate_score'],
                    "Market Demand": crop['market_score'],
                    "Risk Level": 100 - crop['risk_score']  # Invert for better visualization
                })
            
            comparison_df = pd.DataFrame(comparison_data)
            
            fig = px.line_polar(
                comparison_df,
                r="Overall Score",
                theta="Crop",
                line_close=True,
                title="Crop Suitability Radar Chart"
            )
            st.plotly_chart(fig, use_container_width=True)
            
            # Detailed analysis
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("### 🌍 Seasonal Calendar")
                
                seasonal_calendar = recommendations['seasonal_calendar']
                
                calendar_df = pd.DataFrame(seasonal_calendar)
                
                fig_calendar = px.timeline(
                    calendar_df,
                    x_start="start_date",
                    x_end="end_date",
                    y="crop",
                    color="season",
                    title="Optimal Planting Calendar"
                )
                st.plotly_chart(fig_calendar, use_container_width=True)
            
            with col2:
                st.markdown("### 💹 Market Trends")
                
                market_trends = recommendations['market_trends']
                
                # Create trend visualization
                trend_data = []
                months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", 
                         "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
                
                for crop_name, trend in market_trends.items():
                    for i, month in enumerate(months):
                        trend_data.append({
                            "Month": month,
                            "Crop": crop_name,
                            "Price_Index": trend[i]
                        })
                
                trend_df = pd.DataFrame(trend_data)
                
                fig_trend = px.line(
                    trend_df,
                    x="Month",
                    y="Price_Index",
                    color="Crop",
                    title="Seasonal Price Trends"
                )
                st.plotly_chart(fig_trend, use_container_width=True)
            
            # Risk analysis
            st.markdown("### ⚠️ Risk Analysis")
            
            risk_analysis = recommendations['risk_analysis']
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.markdown("#### 🌡️ Climate Risks")
                for risk in risk_analysis['climate_risks']:
                    severity = "🔴" if risk['severity'] == "High" else "🟡" if risk['severity'] == "Medium" else "🟢"
                    st.write(f"{severity} {risk['risk']}: {risk['severity']}")
            
            with col2:
                st.markdown("#### 📈 Market Risks")
                for risk in risk_analysis['market_risks']:
                    severity = "🔴" if risk['severity'] == "High" else "🟡" if risk['severity'] == "Medium" else "🟢"
                    st.write(f"{severity} {risk['risk']}: {risk['severity']}")
            
            with col3:
                st.markdown("#### 🛡️ Mitigation Strategies")
                for strategy in risk_analysis['mitigation_strategies']:
                    st.write(f"• {strategy}")
            
            # Implementation plan
            st.markdown("### 📋 Implementation Plan")
            
            implementation = recommendations['implementation_plan']
            
            for phase, details in implementation.items():
                with st.expander(f"📅 {phase}"):
                    st.markdown("**Activities:**")
                    for activity in details['activities']:
                        st.write(f"• {activity}")
                    
                    st.markdown("**Timeline:**")
                    st.write(f"Duration: {details['duration']}")
                    
                    st.markdown("**Resources Required:**")
                    for resource in details['resources']:
                        st.write(f"• {resource}")
            
            # Alternative options
            st.markdown("### 🔄 Alternative Options")
            
            alternatives = recommendations['alternatives']
            
            for alt in alternatives:
                with st.expander(f"🌱 {alt['name']} - Alternative Option"):
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.write(f"**Why Consider:** {alt['reason']}")
                        st.write(f"**Suitability:** {alt['suitability']}")
                        st.write(f"**Investment:** ₹{alt['investment']:,}")
                    
                    with col2:
                        st.write(f"**Expected Return:** ₹{alt['expected_return']:,}")
                        st.write(f"**Risk Level:** {alt['risk_level']}")
                        st.write(f"**Market Potential:** {alt['market_potential']}")

def generate_crop_recommendations(state, district, agro_climatic_zone, current_season, 
                                planning_season, soil_type, soil_ph, soil_depth, farm_size,
                                irrigation_source, water_availability, farming_experience,
                                investment_capacity, risk_tolerance, market_focus,
                                price_preference, crop_category, value_addition,
                                annual_rainfall, avg_temperature, humidity_level,
                                frost_occurrence, wind_speed, natural_disasters, planting_date):
    """Generate comprehensive crop recommendations"""
    
    # Define crop database
    crop_database = get_crop_database()
    
    # Score crops based on various factors
    scored_crops = []
    
    for crop in crop_database:
        score = calculate_crop_score(
            crop, state, agro_climatic_zone, soil_type, soil_ph, 
            irrigation_source, water_availability, annual_rainfall,
            avg_temperature, farming_experience, investment_capacity,
            risk_tolerance, market_focus, crop_category, farm_size
        )
        
        if score > 50:  # Only include reasonably suitable crops
            crop['score'] = score
            crop['profit_score'] = calculate_profit_score(crop, market_focus, price_preference)
            crop['climate_score'] = calculate_climate_score(crop, agro_climatic_zone, annual_rainfall, avg_temperature)
            crop['market_score'] = calculate_market_score(crop, market_focus, state)
            crop['risk_score'] = calculate_risk_score(crop, natural_disasters, water_availability)
            
            scored_crops.append(crop)
    
    # Sort by overall score
    scored_crops.sort(key=lambda x: x['score'], reverse=True)
    
    # Generate additional analysis
    seasonal_calendar = generate_seasonal_calendar(scored_crops[:5], planning_season)
    market_trends = generate_market_trends(scored_crops[:5])
    risk_analysis = generate_risk_analysis(scored_crops[:3], natural_disasters, agro_climatic_zone)
    implementation_plan = generate_implementation_plan(scored_crops[0] if scored_crops else None, planting_date)
    alternatives = generate_alternatives(scored_crops, risk_tolerance, investment_capacity)
    
    return {
        'top_recommendations': scored_crops[:10],
        'seasonal_calendar': seasonal_calendar,
        'market_trends': market_trends,
        'risk_analysis': risk_analysis,
        'implementation_plan': implementation_plan,
        'alternatives': alternatives
    }

def get_crop_database():
    """Get comprehensive crop database"""
    
    return [
        {
            'name': 'Wheat',
            'category': 'Food Grains',
            'growing_period': 120,
            'yield': 4.5,
            'investment': 45000,
            'revenue': 135000,
            'profit': 90000,
            'profit_margin': 66.7,
            'roi': 200,
            'current_price': 30,
            'price_trend': 'Stable',
            'demand_level': 'High',
            'competition': 'Medium',
            'water_requirement': 'Medium',
            'soil_preference': ['Alluvial', 'Black Cotton', 'Loamy'],
            'climate_preference': 'Rabi',
            'temperature_range': [15, 25],
            'rainfall_range': [400, 800],
            'suitability': {
                'Soil Match': 'Excellent',
                'Climate Fit': 'Good',
                'Water Needs': 'Moderate',
                'Market Access': 'Excellent'
            }
        },
        {
            'name': 'Rice',
            'category': 'Food Grains',
            'growing_period': 130,
            'yield': 6.0,
            'investment': 55000,
            'revenue': 180000,
            'profit': 125000,
            'profit_margin': 69.4,
            'roi': 227,
            'current_price': 30,
            'price_trend': 'Increasing',
            'demand_level': 'Very High',
            'competition': 'High',
            'water_requirement': 'High',
            'soil_preference': ['Alluvial', 'Clay'],
            'climate_preference': 'Kharif',
            'temperature_range': [20, 35],
            'rainfall_range': [1000, 2000],
            'suitability': {
                'Soil Match': 'Good',
                'Climate Fit': 'Excellent',
                'Water Needs': 'High',
                'Market Access': 'Excellent'
            }
        },
        {
            'name': 'Cotton',
            'category': 'Cash Crops',
            'growing_period': 180,
            'yield': 2.5,
            'investment': 75000,
            'revenue': 200000,
            'profit': 125000,
            'profit_margin': 62.5,
            'roi': 167,
            'current_price': 80,
            'price_trend': 'Volatile',
            'demand_level': 'High',
            'competition': 'Medium',
            'water_requirement': 'Medium',
            'soil_preference': ['Black Cotton', 'Alluvial'],
            'climate_preference': 'Kharif',
            'temperature_range': [25, 35],
            'rainfall_range': [600, 1200],
            'suitability': {
                'Soil Match': 'Excellent',
                'Climate Fit': 'Good',
                'Water Needs': 'Moderate',
                'Market Access': 'Good'
            }
        },
        {
            'name': 'Tomato',
            'category': 'Vegetables',
            'growing_period': 90,
            'yield': 40,
            'investment': 80000,
            'revenue': 400000,
            'profit': 320000,
            'profit_margin': 80,
            'roi': 400,
            'current_price': 10,
            'price_trend': 'Seasonal',
            'demand_level': 'Very High',
            'competition': 'High',
            'water_requirement': 'High',
            'soil_preference': ['Loamy', 'Sandy'],
            'climate_preference': 'All Seasons',
            'temperature_range': [18, 30],
            'rainfall_range': [400, 800],
            'suitability': {
                'Soil Match': 'Good',
                'Climate Fit': 'Good',
                'Water Needs': 'High',
                'Market Access': 'Excellent'
            }
        },
        {
            'name': 'Soybean',
            'category': 'Oilseeds',
            'growing_period': 100,
            'yield': 2.8,
            'investment': 40000,
            'revenue': 140000,
            'profit': 100000,
            'profit_margin': 71.4,
            'roi': 250,
            'current_price': 50,
            'price_trend': 'Increasing',
            'demand_level': 'High',
            'competition': 'Medium',
            'water_requirement': 'Medium',
            'soil_preference': ['Black Cotton', 'Red Laterite'],
            'climate_preference': 'Kharif',
            'temperature_range': [20, 30],
            'rainfall_range': [600, 1000],
            'suitability': {
                'Soil Match': 'Excellent',
                'Climate Fit': 'Good',
                'Water Needs': 'Moderate',
                'Market Access': 'Good'
            }
        },
        {
            'name': 'Sugarcane',
            'category': 'Cash Crops',
            'growing_period': 365,
            'yield': 80,
            'investment': 120000,
            'revenue': 320000,
            'profit': 200000,
            'profit_margin': 62.5,
            'roi': 167,
            'current_price': 4,
            'price_trend': 'Stable',
            'demand_level': 'High',
            'competition': 'Medium',
            'water_requirement': 'Very High',
            'soil_preference': ['Alluvial', 'Black Cotton'],
            'climate_preference': 'Annual',
            'temperature_range': [20, 35],
            'rainfall_range': [1000, 1500],
            'suitability': {
                'Soil Match': 'Good',
                'Climate Fit': 'Good',
                'Water Needs': 'Very High',
                'Market Access': 'Good'
            }
        }
    ]

def calculate_crop_score(crop, state, agro_climatic_zone, soil_type, soil_ph,
                        irrigation_source, water_availability, annual_rainfall,
                        avg_temperature, farming_experience, investment_capacity,
                        risk_tolerance, market_focus, crop_category, farm_size):
    """Calculate overall suitability score for a crop"""
    
    score = 0
    
    # Soil compatibility (25 points)
    if soil_type in crop['soil_preference']:
        score += 25
    elif len(crop['soil_preference']) > 2:  # Flexible crop
        score += 15
    else:
        score += 5
    
    # Climate compatibility (25 points)
    temp_min, temp_max = crop['temperature_range']
    rain_min, rain_max = crop['rainfall_range']
    
    if temp_min <= avg_temperature <= temp_max:
        score += 15
    else:
        temp_penalty = min(abs(avg_temperature - temp_min), abs(avg_temperature - temp_max))
        score += max(0, 15 - temp_penalty)
    
    if rain_min <= annual_rainfall <= rain_max:
        score += 10
    else:
        rain_penalty = min(abs(annual_rainfall - rain_min), abs(annual_rainfall - rain_max)) / 100
        score += max(0, 10 - rain_penalty)
    
    # Water availability match (20 points)
    water_needs = crop['water_requirement']
    water_match = {
        ('Low', 'Abundant'): 20, ('Low', 'Adequate'): 18, ('Low', 'Limited'): 15, ('Low', 'Scarce'): 10,
        ('Medium', 'Abundant'): 20, ('Medium', 'Adequate'): 20, ('Medium', 'Limited'): 12, ('Medium', 'Scarce'): 5,
        ('High', 'Abundant'): 20, ('High', 'Adequate'): 18, ('High', 'Limited'): 8, ('High', 'Scarce'): 2,
        ('Very High', 'Abundant'): 20, ('Very High', 'Adequate'): 15, ('Very High', 'Limited'): 5, ('Very High', 'Scarce'): 0
    }
    score += water_match.get((water_needs, water_availability), 10)
    
    # Market factors (15 points)
    if crop['category'] in crop_category:
        score += 10
    
    demand_scores = {'Very High': 5, 'High': 4, 'Medium': 3, 'Low': 1}
    score += demand_scores.get(crop['demand_level'], 2)
    
    # Investment compatibility (10 points)
    investment_ranges = {
        'Low (₹10,000-50,000)': (10000, 50000),
        'Medium (₹50,000-2,00,000)': (50000, 200000),
        'High (₹2,00,000+)': (200000, 1000000)
    }
    
    min_inv, max_inv = investment_ranges.get(investment_capacity, (50000, 200000))
    if min_inv <= crop['investment'] <= max_inv:
        score += 10
    elif crop['investment'] < min_inv:
        score += 8  # Can afford it easily
    else:
        score += 3  # Might be stretching budget
    
    # Experience factor (5 points)
    exp_scores = {
        'Beginner (0-2 years)': {'Food Grains': 5, 'Vegetables': 3, 'Cash Crops': 1},
        'Intermediate (2-10 years)': {'Food Grains': 5, 'Vegetables': 5, 'Cash Crops': 4},
        'Expert (10+ years)': {'Food Grains': 5, 'Vegetables': 5, 'Cash Crops': 5}
    }
    score += exp_scores.get(farming_experience, {}).get(crop['category'], 3)
    
    return min(100, score)

def calculate_profit_score(crop, market_focus, price_preference):
    """Calculate profit potential score"""
    
    score = crop['roi'] / 5  # Base score from ROI
    
    if price_preference == "High Profit Potential":
        score += crop['profit_margin']
    elif price_preference == "Quick Returns":
        score += 100 - crop['growing_period'] / 2
    else:  # Stable prices
        if crop['price_trend'] == 'Stable':
            score += 20
    
    return min(100, score)

def calculate_climate_score(crop, agro_climatic_zone, annual_rainfall, avg_temperature):
    """Calculate climate suitability score"""
    
    score = 50  # Base score
    
    # Temperature match
    temp_min, temp_max = crop['temperature_range']
    if temp_min <= avg_temperature <= temp_max:
        score += 25
    else:
        penalty = min(abs(avg_temperature - temp_min), abs(avg_temperature - temp_max))
        score += max(0, 25 - penalty * 2)
    
    # Rainfall match
    rain_min, rain_max = crop['rainfall_range']
    if rain_min <= annual_rainfall <= rain_max:
        score += 25
    else:
        penalty = min(abs(annual_rainfall - rain_min), abs(annual_rainfall - rain_max)) / 50
        score += max(0, 25 - penalty)
    
    return min(100, score)

def calculate_market_score(crop, market_focus, state):
    """Calculate market accessibility score"""
    
    base_score = 50
    
    # Demand level impact
    demand_bonus = {'Very High': 30, 'High': 20, 'Medium': 10, 'Low': 0}
    base_score += demand_bonus.get(crop['demand_level'], 10)
    
    # Competition impact
    competition_penalty = {'Low': 0, 'Medium': -10, 'High': -20}
    base_score += competition_penalty.get(crop['competition'], -10)
    
    # Market focus alignment
    if market_focus == "Export Market" and crop['category'] in ['Cash Crops', 'Spices']:
        base_score += 20
    elif market_focus == "Local Market" and crop['category'] in ['Vegetables', 'Food Grains']:
        base_score += 15
    
    return min(100, base_score)

def calculate_risk_score(crop, natural_disasters, water_availability):
    """Calculate risk level (higher score = higher risk)"""
    
    risk_score = 30  # Base risk
    
    # Water dependency risk
    water_risk = {'Low': 0, 'Medium': 10, 'High': 20, 'Very High': 30}
    risk_score += water_risk.get(crop['water_requirement'], 15)
    
    # Natural disaster vulnerability
    if 'Drought' in natural_disasters and crop['water_requirement'] in ['High', 'Very High']:
        risk_score += 20
    
    if 'Flood' in natural_disasters and crop['category'] == 'Vegetables':
        risk_score += 15
    
    if 'Pest Outbreaks' in natural_disasters and crop['category'] == 'Cash Crops':
        risk_score += 10
    
    # Market volatility
    if crop['price_trend'] == 'Volatile':
        risk_score += 15
    
    return min(100, risk_score)

def generate_seasonal_calendar(crops, planning_season):
    """Generate optimal planting calendar"""
    
    calendar = []
    
    seasonal_windows = {
        'Kharif': {'start': 'Jun-01', 'end': 'Oct-31'},
        'Rabi': {'start': 'Nov-01', 'end': 'Mar-31'},
        'Zaid': {'start': 'Apr-01', 'end': 'Jun-30'}
    }
    
    for crop in crops:
        if crop['climate_preference'] != 'All Seasons':
            season = crop['climate_preference']
        else:
            season = planning_season.replace('Next ', '')
        
        calendar.append({
            'crop': crop['name'],
            'season': season,
            'start_date': f"2024-{seasonal_windows.get(season, seasonal_windows['Kharif'])['start']}",
            'end_date': f"2024-{seasonal_windows.get(season, seasonal_windows['Kharif'])['end']}"
        })
    
    return calendar

def generate_market_trends(crops):
    """Generate seasonal market trends for crops"""
    
    trends = {}
    
    # Generate sample trend data (12 months)
    np.random.seed(42)
    
    for crop in crops:
        if crop['category'] == 'Vegetables':
            # Vegetables have more seasonal variation
            trend = 100 + 20 * np.sin(np.linspace(0, 2*np.pi, 12)) + np.random.normal(0, 5, 12)
        elif crop['category'] == 'Cash Crops':
            # Cash crops have market-driven variations
            trend = 100 + 10 * np.sin(np.linspace(0, 4*np.pi, 12)) + np.random.normal(0, 8, 12)
        else:
            # Food grains are more stable
            trend = 100 + 5 * np.sin(np.linspace(0, 2*np.pi, 12)) + np.random.normal(0, 3, 12)
        
        trends[crop['name']] = [max(80, min(120, x)) for x in trend]
    
    return trends

def generate_risk_analysis(top_crops, natural_disasters, agro_climatic_zone):
    """Generate comprehensive risk analysis"""
    
    climate_risks = []
    market_risks = []
    mitigation_strategies = []
    
    # Climate risks based on region and disasters
    if 'Drought' in natural_disasters:
        climate_risks.append({'risk': 'Water Stress', 'severity': 'High'})
        mitigation_strategies.append('Install drip irrigation system')
        mitigation_strategies.append('Choose drought-resistant varieties')
    
    if 'Flood' in natural_disasters:
        climate_risks.append({'risk': 'Waterlogging', 'severity': 'Medium'})
        mitigation_strategies.append('Improve field drainage')
        mitigation_strategies.append('Use raised bed cultivation')
    
    if agro_climatic_zone in ['Arid', 'Semi-Arid']:
        climate_risks.append({'risk': 'Heat Stress', 'severity': 'Medium'})
        mitigation_strategies.append('Provide shade during extreme heat')
    
    # Market risks
    market_risks.append({'risk': 'Price Volatility', 'severity': 'Medium'})
    market_risks.append({'risk': 'Storage Losses', 'severity': 'Low'})
    
    if any(crop['competition'] == 'High' for crop in top_crops):
        market_risks.append({'risk': 'High Competition', 'severity': 'Medium'})
        mitigation_strategies.append('Focus on quality improvement')
        mitigation_strategies.append('Explore direct marketing channels')
    
    # General mitigation strategies
    mitigation_strategies.extend([
        'Diversify crop portfolio',
        'Get crop insurance',
        'Regular soil and water testing',
        'Join farmer producer organizations'
    ])
    
    return {
        'climate_risks': climate_risks,
        'market_risks': market_risks,
        'mitigation_strategies': mitigation_strategies[:8]  # Top 8 strategies
    }

def generate_implementation_plan(top_crop, planting_date):
    """Generate step-by-step implementation plan"""
    
    if not top_crop:
        return {}
    
    plan = {
        'Pre-Planting (2-4 weeks before)': {
            'duration': '2-4 weeks',
            'activities': [
                'Soil testing and analysis',
                'Field preparation and plowing',
                'Arrange quality seeds/seedlings',
                'Set up irrigation system',
                'Purchase fertilizers and inputs'
            ],
            'resources': [
                'Soil testing kit or laboratory',
                'Farm machinery or hiring',
                'Certified seeds',
                'Irrigation equipment',
                'Fertilizers and pesticides'
            ]
        },
        'Planting Phase (1-2 weeks)': {
            'duration': '1-2 weeks',
            'activities': [
                'Seed treatment and preparation',
                'Sowing at optimal spacing',
                'Initial irrigation',
                'Apply basal fertilizers',
                'Mulching if required'
            ],
            'resources': [
                'Seeds/seedlings',
                'Sowing equipment',
                'Water source',
                'Fertilizers',
                'Mulching material'
            ]
        },
        'Growing Phase (60-150 days)': {
            'duration': f"{top_crop['growing_period']} days",
            'activities': [
                'Regular monitoring and care',
                'Timely irrigation',
                'Fertilizer application schedule',
                'Pest and disease management',
                'Weeding and intercultural operations'
            ],
            'resources': [
                'Irrigation system',
                'Fertilizers and nutrients',
                'Pesticides if needed',
                'Labor for field operations',
                'Monitoring equipment'
            ]
        },
        'Harvesting & Post-Harvest': {
            'duration': '2-3 weeks',
            'activities': [
                'Monitor crop maturity',
                'Harvesting at right time',
                'Proper drying and cleaning',
                'Grading and packaging',
                'Storage or immediate sale'
            ],
            'resources': [
                'Harvesting equipment',
                'Drying facilities',
                'Storage structures',
                'Packaging materials',
                'Transportation'
            ]
        }
    }
    
    return plan

def generate_alternatives(scored_crops, risk_tolerance, investment_capacity):
    """Generate alternative crop options"""
    
    alternatives = []
    
    # Get different risk profiles
    if risk_tolerance == "Conservative":
        # Low-risk, stable income crops
        safe_crops = [crop for crop in scored_crops if crop['price_trend'] == 'Stable' and crop['risk_score'] < 50]
        if safe_crops:
            crop = safe_crops[0]
            alternatives.append({
                'name': crop['name'],
                'reason': 'Low risk with stable returns',
                'suitability': 'Safe choice for conservative farmers',
                'investment': crop['investment'],
                'expected_return': crop['profit'],
                'risk_level': 'Low',
                'market_potential': 'Stable'
            })
    
    elif risk_tolerance == "Aggressive":
        # High-return, higher risk crops
        high_return_crops = [crop for crop in scored_crops if crop['roi'] > 300]
        if high_return_crops:
            crop = high_return_crops[0]
            alternatives.append({
                'name': crop['name'],
                'reason': 'High profit potential',
                'suitability': 'Good for experienced farmers willing to take risks',
                'investment': crop['investment'],
                'expected_return': crop['profit'],
                'risk_level': 'High',
                'market_potential': 'Very High'
            })
    
    # Mixed cropping option
    alternatives.append({
        'name': 'Mixed Cropping System',
        'reason': 'Diversified risk and steady income',
        'suitability': 'Suitable for all farmers',
        'investment': 60000,
        'expected_return': 80000,
        'risk_level': 'Medium',
        'market_potential': 'Good'
    })
    
    # Organic farming option
    alternatives.append({
        'name': 'Organic Farming',
        'reason': 'Premium prices and sustainable farming',
        'suitability': 'Growing market demand',
        'investment': 50000,
        'expected_return': 90000,
        'risk_level': 'Medium',
        'market_potential': 'Growing'
    })
    
    return alternatives[:4]  # Return top 4 alternatives

# Helper functions for geo-location data
def load_states_data():
    """Load Indian states and districts data"""
    try:
        with open('data/indian_states_districts.json', 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        st.error("States data file not found. Using default data.")
        return {
            "states": [
                {
                    "name": "Uttar Pradesh",
                    "districts": ["Lucknow", "Kanpur", "Varanasi", "Agra", "Allahabad"],
                    "agro_climatic_zone": "Sub-humid",
                    "avg_rainfall": 1000,
                    "avg_temperature": 25,
                    "latitude": 26.8467,
                    "longitude": 80.9462
                }
            ]
        }

def load_agro_climatic_zones():
    """Load agro-climatic zones data"""
    try:
        with open('data/agro_climatic_zones.json', 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        st.error("Agro-climatic zones data file not found. Using default data.")
        return {
            "zones": [
                {
                    "name": "Semi-Arid",
                    "description": "Moderate rainfall regions",
                    "rainfall_range": [500, 1000],
                    "temperature_range": [20, 40]
                }
            ]
        }

def get_zone_index(zone_name):
    """Get index of zone in dropdown list"""
    zones = ["Semi-Arid", "Sub-humid", "Humid", "Arid", "Coastal", "Hill Zone"]
    try:
        return zones.index(zone_name)
    except ValueError:
        return 0

def get_zone_crops(zone_name, agro_zones_data):
    """Get suitable crops for a specific agro-climatic zone"""
    for zone in agro_zones_data['zones']:
        if zone['name'] == zone_name:
            return zone.get('suitable_crops', [])
    return []

def get_crop_suitability(crop_name, agro_zones_data):
    """Get suitability information for a specific crop"""
    crop_suitability = agro_zones_data.get('crop_suitability', {})
    return crop_suitability.get(crop_name, {})
