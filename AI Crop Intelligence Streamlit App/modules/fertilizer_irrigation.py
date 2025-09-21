import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px

def show():
    st.header("🧪 Smart Fertilizer & Irrigation Recommender")
    st.markdown("Get optimal fertilizer and irrigation recommendations using soil and moisture data")
    
    # Crop and field information
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 🌾 Crop Information")
        crop_type = st.selectbox(
            "Crop Type:",
            ["Wheat", "Rice", "Corn", "Soybean", "Cotton", "Tomato", "Potato", "Onion"]
        )
        
        growth_stage = st.selectbox(
            "Current Growth Stage:",
            ["Seedling", "Vegetative", "Flowering", "Fruit Development", "Maturity"]
        )
        
        field_area = st.number_input(
            "Field Area (hectares):",
            min_value=0.1, max_value=1000.0, value=5.0, step=0.1
        )
    
    with col2:
        st.markdown("### 🌍 Field Location")
        location = st.selectbox(
            "Location:",
            ["North India", "Central India", "South India", "East India", "West India"]
        )
        
        season = st.selectbox(
            "Season:",
            ["Kharif (Monsoon)", "Rabi (Winter)", "Zaid (Summer)"]
        )
        
        farming_system = st.selectbox(
            "Farming System:",
            ["Conventional", "Organic", "Integrated", "Precision Agriculture"]
        )
    
    # Soil parameters
    st.markdown("### 🏔️ Soil Analysis")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        soil_ph = st.slider("Soil pH:", 4.0, 9.0, 6.5, 0.1)
        organic_matter = st.slider("Organic Matter (%):", 0.5, 8.0, 2.5, 0.1)
        soil_texture = st.selectbox("Soil Texture:", ["Sandy", "Loamy", "Clay", "Silty"])
    
    with col2:
        nitrogen = st.number_input("Available Nitrogen (kg/ha):", 0, 300, 80)
        phosphorus = st.number_input("Available Phosphorus (kg/ha):", 0, 100, 25)
        potassium = st.number_input("Available Potassium (kg/ha):", 0, 400, 150)
    
    with col3:
        soil_moisture = st.slider("Current Soil Moisture (%):", 0, 100, 45)
        water_holding_capacity = st.slider("Water Holding Capacity:", 1, 10, 6)
        drainage = st.selectbox("Soil Drainage:", ["Poor", "Moderate", "Good", "Excellent"])
    
    # Environmental conditions
    st.markdown("### 🌤️ Environmental Conditions")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        temperature = st.number_input("Avg Temperature (°C):", 5, 45, 25)
    with col2:
        humidity = st.number_input("Relative Humidity (%):", 30, 95, 65)
    with col3:
        rainfall = st.number_input("Recent Rainfall (mm):", 0, 200, 15)
    with col4:
        wind_speed = st.number_input("Wind Speed (km/h):", 0, 50, 10)
    
    # Water source and irrigation
    with st.expander("💧 Water Source & Irrigation"):
        col1, col2 = st.columns(2)
        
        with col1:
            water_source = st.selectbox(
                "Water Source:",
                ["Groundwater", "Surface Water", "Rainwater", "Mixed Sources"]
            )
            
            water_quality = st.selectbox(
                "Water Quality:",
                ["Excellent", "Good", "Moderate", "Poor", "Saline"]
            )
        
        with col2:
            irrigation_method = st.selectbox(
                "Current Irrigation Method:",
                ["Flood Irrigation", "Furrow Irrigation", "Drip Irrigation", "Sprinkler", "None"]
            )
            
            irrigation_efficiency = st.slider("Irrigation Efficiency (%):", 30, 95, 70)
    
    if st.button("🎯 Generate Recommendations", type="primary"):
        with st.spinner("Analyzing soil and environmental data..."):
            recommendations = generate_recommendations(
                crop_type, growth_stage, field_area, location, season, farming_system,
                soil_ph, organic_matter, soil_texture, nitrogen, phosphorus, potassium,
                soil_moisture, water_holding_capacity, drainage, temperature, humidity,
                rainfall, wind_speed, water_source, water_quality, irrigation_method,
                irrigation_efficiency
            )
            
            st.success("Smart recommendations generated!")
            
            # Main recommendations
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("### 🧪 Fertilizer Recommendations")
                
                fertilizer_rec = recommendations['fertilizer']
                
                # NPK requirements
                st.markdown("#### 🔬 NPK Requirements")
                npk_data = {
                    "Nutrient": ["Nitrogen (N)", "Phosphorus (P)", "Potassium (K)"],
                    "Required": [fertilizer_rec['nitrogen'], fertilizer_rec['phosphorus'], fertilizer_rec['potassium']],
                    "Current": [nitrogen, phosphorus, potassium]
                }
                
                npk_df = pd.DataFrame(npk_data)
                npk_df["Deficit"] = npk_df["Required"] - npk_df["Current"]
                
                fig_npk = px.bar(
                    npk_df, 
                    x="Nutrient", 
                    y=["Current", "Required"],
                    title="NPK Status vs Requirements",
                    barmode="group"
                )
                st.plotly_chart(fig_npk, use_container_width=True)
                
                # Fertilizer schedule
                st.markdown("#### 📅 Application Schedule")
                for application in fertilizer_rec['schedule']:
                    with st.expander(f"{application['stage']} - {application['timing']}"):
                        st.write(f"**Fertilizer:** {application['fertilizer']}")
                        st.write(f"**Quantity:** {application['quantity']}")
                        st.write(f"**Method:** {application['method']}")
                        st.write(f"**Notes:** {application['notes']}")
            
            with col2:
                st.markdown("### 💧 Irrigation Recommendations")
                
                irrigation_rec = recommendations['irrigation']
                
                # Water requirements
                st.metric(
                    "Daily Water Requirement",
                    f"{irrigation_rec['daily_requirement']:.1f} mm",
                    f"{irrigation_rec['weekly_requirement']:.1f} mm/week"
                )
                
                st.metric(
                    "Irrigation Frequency",
                    irrigation_rec['frequency'],
                    irrigation_rec['duration']
                )
                
                # Irrigation efficiency
                current_efficiency = irrigation_efficiency
                recommended_efficiency = irrigation_rec['target_efficiency']
                
                fig_efficiency = go.Figure(go.Indicator(
                    mode = "gauge+number+delta",
                    value = current_efficiency,
                    domain = {'x': [0, 1], 'y': [0, 1]},
                    title = {'text': "Irrigation Efficiency"},
                    delta = {'reference': recommended_efficiency},
                    gauge = {
                        'axis': {'range': [None, 100]},
                        'bar': {'color': "darkblue"},
                        'steps': [
                            {'range': [0, 50], 'color': "lightgray"},
                            {'range': [50, 80], 'color': "gray"},
                            {'range': [80, 100], 'color': "lightgreen"}
                        ],
                        'threshold': {
                            'line': {'color': "red", 'width': 4},
                            'thickness': 0.75,
                            'value': recommended_efficiency
                        }
                    }
                ))
                st.plotly_chart(fig_efficiency, use_container_width=True)
                
                # Irrigation schedule
                st.markdown("#### 🗓️ Irrigation Schedule")
                for schedule in irrigation_rec['schedule']:
                    st.write(f"• **{schedule['day']}:** {schedule['amount']} mm - {schedule['method']}")
            
            # Soil health improvement
            st.markdown("### 🌱 Soil Health Improvement Plan")
            
            soil_rec = recommendations['soil_health']
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.markdown("#### 🎯 Immediate Actions")
                for action in soil_rec['immediate']:
                    st.write(f"• {action}")
            
            with col2:
                st.markdown("#### 📅 Medium-term (3-6 months)")
                for action in soil_rec['medium_term']:
                    st.write(f"• {action}")
            
            with col3:
                st.markdown("#### 🎨 Long-term (1+ years)")
                for action in soil_rec['long_term']:
                    st.write(f"• {action}")
            
            # Cost analysis
            st.markdown("### 💰 Cost Analysis")
            
            cost_analysis = recommendations['cost_analysis']
            
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric(
                    "Fertilizer Cost",
                    f"₹{cost_analysis['fertilizer_cost']:,.0f}",
                    f"₹{cost_analysis['fertilizer_cost_per_ha']:,.0f}/ha"
                )
            
            with col2:
                st.metric(
                    "Irrigation Cost",
                    f"₹{cost_analysis['irrigation_cost']:,.0f}",
                    f"₹{cost_analysis['irrigation_cost_per_ha']:,.0f}/ha"
                )
            
            with col3:
                st.metric(
                    "Total Investment",
                    f"₹{cost_analysis['total_cost']:,.0f}",
                    f"₹{cost_analysis['total_cost_per_ha']:,.0f}/ha"
                )
            
            with col4:
                st.metric(
                    "Expected ROI",
                    f"{cost_analysis['roi']:.1f}%",
                    "Yield increase"
                )
            
            # Environmental impact
            st.markdown("### 🌍 Environmental Impact")
            
            env_impact = recommendations['environmental_impact']
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("#### 🌿 Positive Impacts")
                for impact in env_impact['positive']:
                    st.success(f"✅ {impact}")
            
            with col2:
                st.markdown("#### ⚠️ Mitigation Measures")
                for measure in env_impact['mitigation']:
                    st.info(f"🛡️ {measure}")
            
            # Monitoring recommendations
            st.markdown("### 📊 Monitoring & Adjustments")
            
            monitoring = recommendations['monitoring']
            
            for item in monitoring:
                with st.expander(f"📈 {item['parameter']}"):
                    st.write(f"**Frequency:** {item['frequency']}")
                    st.write(f"**Method:** {item['method']}")
                    st.write(f"**Target Range:** {item['target_range']}")
                    st.write(f"**Action if out of range:** {item['action']}")

def generate_recommendations(crop_type, growth_stage, field_area, location, season, farming_system,
                           soil_ph, organic_matter, soil_texture, nitrogen, phosphorus, potassium,
                           soil_moisture, water_holding_capacity, drainage, temperature, humidity,
                           rainfall, wind_speed, water_source, water_quality, irrigation_method,
                           irrigation_efficiency):
    """Generate comprehensive fertilizer and irrigation recommendations"""
    
    # Get crop-specific requirements
    crop_requirements = get_crop_requirements(crop_type, growth_stage)
    
    # Generate fertilizer recommendations
    fertilizer_rec = generate_fertilizer_recommendations(
        crop_type, growth_stage, crop_requirements, nitrogen, phosphorus, potassium,
        soil_ph, organic_matter, farming_system, field_area
    )
    
    # Generate irrigation recommendations
    irrigation_rec = generate_irrigation_recommendations(
        crop_type, growth_stage, soil_moisture, water_holding_capacity, drainage,
        temperature, humidity, rainfall, wind_speed, irrigation_method, field_area
    )
    
    # Generate soil health recommendations
    soil_health_rec = generate_soil_health_recommendations(
        soil_ph, organic_matter, soil_texture, nitrogen, phosphorus, potassium
    )
    
    # Calculate costs
    cost_analysis = calculate_costs(fertilizer_rec, irrigation_rec, field_area)
    
    # Environmental impact assessment
    env_impact = assess_environmental_impact(fertilizer_rec, irrigation_rec, farming_system)
    
    # Monitoring recommendations
    monitoring = generate_monitoring_plan(crop_type, growth_stage)
    
    return {
        'fertilizer': fertilizer_rec,
        'irrigation': irrigation_rec,
        'soil_health': soil_health_rec,
        'cost_analysis': cost_analysis,
        'environmental_impact': env_impact,
        'monitoring': monitoring
    }

def get_crop_requirements(crop_type, growth_stage):
    """Get crop-specific nutrient and water requirements"""
    
    # Crop requirements database (kg/ha for nutrients, mm for water)
    requirements = {
        "Wheat": {
            "Seedling": {"N": 20, "P": 15, "K": 25, "water": 3.0},
            "Vegetative": {"N": 80, "P": 40, "K": 60, "water": 5.0},
            "Flowering": {"N": 120, "P": 60, "K": 80, "water": 6.0},
            "Fruit Development": {"N": 100, "P": 60, "K": 100, "water": 5.5},
            "Maturity": {"N": 80, "P": 40, "K": 80, "water": 3.0}
        },
        "Rice": {
            "Seedling": {"N": 30, "P": 20, "K": 30, "water": 8.0},
            "Vegetative": {"N": 100, "P": 50, "K": 80, "water": 12.0},
            "Flowering": {"N": 150, "P": 75, "K": 120, "water": 15.0},
            "Fruit Development": {"N": 120, "P": 75, "K": 150, "water": 12.0},
            "Maturity": {"N": 80, "P": 50, "K": 100, "water": 5.0}
        },
        "Tomato": {
            "Seedling": {"N": 25, "P": 20, "K": 35, "water": 4.0},
            "Vegetative": {"N": 100, "P": 60, "K": 120, "water": 6.0},
            "Flowering": {"N": 120, "P": 80, "K": 180, "water": 7.0},
            "Fruit Development": {"N": 150, "P": 100, "K": 220, "water": 8.0},
            "Maturity": {"N": 100, "P": 60, "K": 150, "water": 6.0}
        }
    }
    
    # Default to wheat if crop not found
    crop_reqs = requirements.get(crop_type, requirements["Wheat"])
    return crop_reqs.get(growth_stage, crop_reqs["Vegetative"])

def generate_fertilizer_recommendations(crop_type, growth_stage, requirements, current_n, 
                                      current_p, current_k, soil_ph, organic_matter, 
                                      farming_system, field_area):
    """Generate detailed fertilizer recommendations"""
    
    # Calculate nutrient deficits
    n_deficit = max(0, requirements["N"] - current_n)
    p_deficit = max(0, requirements["P"] - current_p)
    k_deficit = max(0, requirements["K"] - current_k)
    
    # Adjust for pH and organic matter
    ph_factor = 1.0
    if soil_ph < 6.0:
        ph_factor = 1.2  # Increase fertilizer due to reduced availability
    elif soil_ph > 7.5:
        ph_factor = 1.1
    
    om_factor = max(0.8, 1.2 - (organic_matter * 0.1))  # Higher OM reduces fertilizer need
    
    # Apply adjustment factors
    adjusted_n = n_deficit * ph_factor * om_factor
    adjusted_p = p_deficit * ph_factor * om_factor
    adjusted_k = k_deficit * ph_factor * om_factor
    
    # Generate application schedule
    schedule = generate_fertilizer_schedule(crop_type, growth_stage, adjusted_n, adjusted_p, adjusted_k)
    
    return {
        'nitrogen': adjusted_n,
        'phosphorus': adjusted_p,
        'potassium': adjusted_k,
        'schedule': schedule
    }

def generate_fertilizer_schedule(crop_type, growth_stage, n_needed, p_needed, k_needed):
    """Generate fertilizer application schedule"""
    
    schedule = []
    
    if growth_stage in ["Seedling", "Vegetative"]:
        # Base application
        schedule.append({
            'stage': 'Basal Application',
            'timing': 'At planting',
            'fertilizer': f"DAP + MOP",
            'quantity': f"{p_needed:.0f} kg P + {k_needed*0.5:.0f} kg K per hectare",
            'method': 'Broadcasting and incorporation',
            'notes': 'Apply before sowing and mix with soil'
        })
        
        # First nitrogen application
        schedule.append({
            'stage': 'First N Application',
            'timing': '20-25 days after planting',
            'fertilizer': 'Urea',
            'quantity': f"{n_needed*0.4:.0f} kg N per hectare",
            'method': 'Side dressing',
            'notes': 'Apply when soil is moist'
        })
    
    if growth_stage in ["Vegetative", "Flowering"]:
        # Second nitrogen application
        schedule.append({
            'stage': 'Second N Application',
            'timing': '40-45 days after planting',
            'fertilizer': 'Urea',
            'quantity': f"{n_needed*0.4:.0f} kg N per hectare",
            'method': 'Top dressing',
            'notes': 'Apply before irrigation'
        })
        
        # Potassium top-up
        schedule.append({
            'stage': 'K Top-up',
            'timing': 'Flowering initiation',
            'fertilizer': 'MOP',
            'quantity': f"{k_needed*0.5:.0f} kg K per hectare",
            'method': 'Broadcasting',
            'notes': 'Important for fruit/grain development'
        })
    
    if growth_stage in ["Flowering", "Fruit Development"]:
        # Final nitrogen application
        schedule.append({
            'stage': 'Final N Application',
            'timing': 'Early flowering',
            'fertilizer': 'Urea',
            'quantity': f"{n_needed*0.2:.0f} kg N per hectare",
            'method': 'Foliar spray (if needed)',
            'notes': 'Light application to support grain filling'
        })
    
    return schedule

def generate_irrigation_recommendations(crop_type, growth_stage, soil_moisture, water_holding_capacity,
                                      drainage, temperature, humidity, rainfall, wind_speed,
                                      irrigation_method, field_area):
    """Generate irrigation recommendations"""
    
    # Get crop water requirements
    crop_requirements = get_crop_requirements(crop_type, growth_stage)
    base_water_need = crop_requirements["water"]
    
    # Calculate ET adjustments
    et_factor = calculate_et_factor(temperature, humidity, wind_speed)
    adjusted_water_need = base_water_need * et_factor
    
    # Account for recent rainfall
    effective_rainfall = min(rainfall, adjusted_water_need * 0.8)  # Maximum 80% efficiency
    net_water_need = max(0, adjusted_water_need - effective_rainfall)
    
    # Adjust for soil moisture deficit
    moisture_deficit = max(0, 70 - soil_moisture)  # Target 70% moisture
    moisture_adjustment = moisture_deficit * 0.1
    
    daily_requirement = net_water_need + moisture_adjustment
    weekly_requirement = daily_requirement * 7
    
    # Determine irrigation frequency and duration
    frequency, duration = determine_irrigation_schedule(
        daily_requirement, soil_moisture, water_holding_capacity, drainage
    )
    
    # Calculate target efficiency
    target_efficiency = get_target_efficiency(irrigation_method)
    
    # Generate weekly schedule
    schedule = generate_irrigation_schedule(daily_requirement, frequency)
    
    return {
        'daily_requirement': daily_requirement,
        'weekly_requirement': weekly_requirement,
        'frequency': frequency,
        'duration': duration,
        'target_efficiency': target_efficiency,
        'schedule': schedule
    }

def calculate_et_factor(temperature, humidity, wind_speed):
    """Calculate evapotranspiration adjustment factor"""
    
    # Base ET factor
    et_factor = 1.0
    
    # Temperature adjustment
    if temperature > 30:
        et_factor += (temperature - 30) * 0.02
    elif temperature < 20:
        et_factor -= (20 - temperature) * 0.01
    
    # Humidity adjustment
    if humidity < 60:
        et_factor += (60 - humidity) * 0.005
    elif humidity > 80:
        et_factor -= (humidity - 80) * 0.003
    
    # Wind speed adjustment
    if wind_speed > 15:
        et_factor += (wind_speed - 15) * 0.01
    
    return max(0.7, min(1.5, et_factor))

def determine_irrigation_schedule(daily_requirement, soil_moisture, water_holding_capacity, drainage):
    """Determine optimal irrigation frequency and duration"""
    
    if daily_requirement < 3:
        frequency = "Every 3-4 days"
        duration = "2-3 hours"
    elif daily_requirement < 6:
        frequency = "Every 2-3 days"
        duration = "3-4 hours"
    else:
        frequency = "Daily"
        duration = "4-5 hours"
    
    # Adjust for soil conditions
    if water_holding_capacity < 4:  # Sandy soil
        frequency = "More frequent, shorter duration"
        duration = "1-2 hours"
    elif drainage == "Poor":
        frequency = "Less frequent, avoid waterlogging"
        duration = "Extended duration"
    
    return frequency, duration

def get_target_efficiency(irrigation_method):
    """Get target irrigation efficiency for different methods"""
    
    efficiencies = {
        "Flood Irrigation": 60,
        "Furrow Irrigation": 65,
        "Sprinkler": 80,
        "Drip Irrigation": 90,
        "None": 40
    }
    
    return efficiencies.get(irrigation_method, 70)

def generate_irrigation_schedule(daily_requirement, frequency):
    """Generate weekly irrigation schedule"""
    
    schedule = []
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    
    if "Daily" in frequency:
        irrigation_days = days
        amount_per_day = daily_requirement
    elif "2-3 days" in frequency:
        irrigation_days = ["Monday", "Wednesday", "Friday"]
        amount_per_day = daily_requirement * 2.3
    elif "3-4 days" in frequency:
        irrigation_days = ["Monday", "Thursday"]
        amount_per_day = daily_requirement * 3.5
    else:
        irrigation_days = ["Tuesday", "Friday"]
        amount_per_day = daily_requirement * 3.5
    
    for day in days:
        if day in irrigation_days:
            schedule.append({
                'day': day,
                'amount': amount_per_day,
                'method': 'Deep irrigation'
            })
        else:
            schedule.append({
                'day': day,
                'amount': 0,
                'method': 'No irrigation'
            })
    
    return schedule

def generate_soil_health_recommendations(soil_ph, organic_matter, soil_texture, nitrogen, phosphorus, potassium):
    """Generate soil health improvement recommendations"""
    
    immediate = []
    medium_term = []
    long_term = []
    
    # pH corrections
    if soil_ph < 6.0:
        immediate.append(f"Apply lime to increase pH from {soil_ph} to 6.5-7.0")
    elif soil_ph > 7.5:
        immediate.append(f"Apply sulfur to decrease pH from {soil_ph} to 6.5-7.0")
    
    # Organic matter improvement
    if organic_matter < 2.0:
        medium_term.append("Increase organic matter through compost/FYM application")
        long_term.append("Practice crop rotation with legumes")
    
    # Nutrient management
    if nitrogen < 50:
        immediate.append("Apply organic nitrogen sources (compost, green manure)")
    
    if phosphorus < 15:
        medium_term.append("Apply rock phosphate or bone meal for slow-release P")
    
    if potassium < 100:
        immediate.append("Apply potassium-rich organic amendments")
    
    # Soil structure improvement
    if soil_texture == "Clay":
        medium_term.append("Add organic matter and sand to improve drainage")
        long_term.append("Practice controlled traffic farming")
    elif soil_texture == "Sandy":
        medium_term.append("Add organic matter to improve water retention")
        long_term.append("Plant cover crops to prevent erosion")
    
    # General recommendations
    long_term.extend([
        "Implement minimal tillage practices",
        "Maintain permanent soil cover",
        "Practice diverse crop rotations"
    ])
    
    return {
        'immediate': immediate,
        'medium_term': medium_term,
        'long_term': long_term
    }

def calculate_costs(fertilizer_rec, irrigation_rec, field_area):
    """Calculate cost analysis for recommendations"""
    
    # Fertilizer costs (₹/kg)
    n_cost = 25  # Urea
    p_cost = 35  # DAP
    k_cost = 20  # MOP
    
    fertilizer_cost_per_ha = (
        fertilizer_rec['nitrogen'] * n_cost +
        fertilizer_rec['phosphorus'] * p_cost +
        fertilizer_rec['potassium'] * k_cost
    )
    
    total_fertilizer_cost = fertilizer_cost_per_ha * field_area
    
    # Irrigation costs (estimated)
    irrigation_cost_per_ha = irrigation_rec['weekly_requirement'] * 52 * 2  # ₹2 per mm
    total_irrigation_cost = irrigation_cost_per_ha * field_area
    
    # Total costs
    total_cost = total_fertilizer_cost + total_irrigation_cost
    total_cost_per_ha = total_cost / field_area
    
    # Estimated ROI (yield increase percentage)
    roi = 15  # Assume 15% yield increase with optimal fertilization/irrigation
    
    return {
        'fertilizer_cost': total_fertilizer_cost,
        'fertilizer_cost_per_ha': fertilizer_cost_per_ha,
        'irrigation_cost': total_irrigation_cost,
        'irrigation_cost_per_ha': irrigation_cost_per_ha,
        'total_cost': total_cost,
        'total_cost_per_ha': total_cost_per_ha,
        'roi': roi
    }

def assess_environmental_impact(fertilizer_rec, irrigation_rec, farming_system):
    """Assess environmental impact of recommendations"""
    
    positive = []
    mitigation = []
    
    # Positive impacts
    if farming_system == "Organic":
        positive.append("Organic practices improve soil biodiversity")
        positive.append("Reduced chemical runoff protects water sources")
    
    positive.extend([
        "Optimized fertilizer use reduces nutrient waste",
        "Efficient irrigation conserves water resources",
        "Improved soil health increases carbon sequestration"
    ])
    
    # Mitigation measures
    mitigation.extend([
        "Use buffer strips to prevent nutrient runoff",
        "Apply fertilizers at optimal timing to reduce losses",
        "Monitor soil and water quality regularly",
        "Implement precision application techniques",
        "Use slow-release fertilizers where possible"
    ])
    
    return {
        'positive': positive,
        'mitigation': mitigation
    }

def generate_monitoring_plan(crop_type, growth_stage):
    """Generate monitoring and adjustment plan"""
    
    monitoring = [
        {
            'parameter': 'Soil Moisture',
            'frequency': 'Daily',
            'method': 'Soil moisture probe or visual inspection',
            'target_range': '60-80% field capacity',
            'action': 'Adjust irrigation frequency and duration'
        },
        {
            'parameter': 'Plant Growth Rate',
            'frequency': 'Weekly',
            'method': 'Height measurement and leaf count',
            'target_range': 'Crop-specific growth benchmarks',
            'action': 'Adjust fertilizer application if growth is slow'
        },
        {
            'parameter': 'Leaf Color and Health',
            'frequency': 'Bi-weekly',
            'method': 'Visual assessment using color charts',
            'target_range': 'Healthy green color, no yellowing',
            'action': 'Apply foliar fertilizers or adjust nutrition program'
        },
        {
            'parameter': 'Soil pH',
            'frequency': 'Monthly',
            'method': 'pH meter or test strips',
            'target_range': '6.0-7.0',
            'action': 'Apply lime or sulfur to adjust pH'
        },
        {
            'parameter': 'Pest and Disease',
            'frequency': 'Bi-weekly',
            'method': 'Field scouting and trap monitoring',
            'target_range': 'Below economic threshold levels',
            'action': 'Implement IPM strategies if needed'
        }
    ]
    
    return monitoring
