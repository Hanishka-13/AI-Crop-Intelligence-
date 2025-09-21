import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta

def show():
    st.header("🌡️ Climate Change Impact Simulation")
    st.markdown("Simulate yield drop/increase under rainfall and temperature variations")
    
    # Base scenario setup
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 🌾 Current Crop Setup")
        crop_type = st.selectbox(
            "Crop Type:",
            ["Wheat", "Rice", "Corn", "Soybean", "Cotton", "Tomato", "Potato"]
        )
        
        current_yield = st.number_input(
            "Current Yield (tons/hectare):",
            min_value=0.1, max_value=100.0, value=5.0, step=0.1
        )
        
        cultivation_area = st.number_input(
            "Cultivation Area (hectares):",
            min_value=0.1, max_value=1000.0, value=10.0, step=0.1
        )
    
    with col2:
        st.markdown("### 🌤️ Current Climate Conditions")
        current_temp = st.number_input(
            "Average Temperature (°C):",
            min_value=5, max_value=45, value=25
        )
        
        current_rainfall = st.number_input(
            "Annual Rainfall (mm):",
            min_value=200, max_value=3000, value=800
        )
        
        growing_season = st.selectbox(
            "Growing Season:",
            ["Kharif (Monsoon)", "Rabi (Winter)", "Zaid (Summer)", "Year-round"]
        )
    
    # Climate change scenarios
    st.markdown("### 🌍 Climate Change Scenarios")
    
    scenario_type = st.radio(
        "Select Simulation Type:",
        ["Predefined Scenarios", "Custom Scenario"]
    )
    
    if scenario_type == "Predefined Scenarios":
        scenario = st.selectbox(
            "Climate Scenario:",
            [
                "RCP 2.6 (Best Case) - +1.5°C by 2100",
                "RCP 4.5 (Moderate) - +2.5°C by 2100", 
                "RCP 6.0 (High) - +3.5°C by 2100",
                "RCP 8.5 (Worst Case) - +4.5°C by 2100"
            ]
        )
        
        time_horizon = st.selectbox(
            "Time Horizon:",
            ["2030 (Near-term)", "2050 (Mid-term)", "2080 (Long-term)", "2100 (End-century)"]
        )
        
        # Get predefined scenario parameters
        temp_change, rainfall_change = get_predefined_scenario(scenario, time_horizon)
        
        col1, col2 = st.columns(2)
        with col1:
            st.info(f"🌡️ Temperature Change: +{temp_change:.1f}°C")
        with col2:
            st.info(f"🌧️ Rainfall Change: {rainfall_change:+.0f}%")
    
    else:  # Custom scenario
        col1, col2 = st.columns(2)
        
        with col1:
            temp_change = st.slider(
                "Temperature Change (°C):",
                -3.0, 6.0, 0.0, 0.1
            )
        
        with col2:
            rainfall_change = st.slider(
                "Rainfall Change (%):",
                -50, 100, 0, 5
            )
    
    # Additional factors
    with st.expander("🔬 Advanced Climate Factors"):
        col1, col2 = st.columns(2)
        
        with col1:
            co2_level = st.slider("CO₂ Concentration (ppm):", 350, 800, 415)
            humidity_change = st.slider("Humidity Change (%):", -30, 30, 0)
        
        with col2:
            extreme_events = st.slider("Extreme Weather Frequency:", 1, 10, 3)
            drought_risk = st.slider("Drought Risk Level:", 1, 10, 4)
    
    if st.button("🔬 Run Climate Simulation", type="primary"):
        with st.spinner("Running climate impact simulation..."):
            simulation_results = run_climate_simulation(
                crop_type, current_yield, cultivation_area, current_temp,
                current_rainfall, growing_season, temp_change, rainfall_change,
                co2_level, humidity_change, extreme_events, drought_risk
            )
            
            st.success("Climate simulation completed!")
            
            # Main impact metrics
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                yield_impact = simulation_results['yield_change_percent']
                color = "normal" if yield_impact >= 0 else "inverse"
                st.metric(
                    "Yield Impact",
                    f"{yield_impact:+.1f}%",
                    f"{simulation_results['new_yield']:.2f} tons/ha",
                    delta_color=color
                )
            
            with col2:
                production_change = simulation_results['production_change']
                st.metric(
                    "Production Change",
                    f"{production_change:+.1f} tons",
                    f"Total: {simulation_results['new_production']:.1f} tons"
                )
            
            with col3:
                risk_level = simulation_results['risk_assessment']
                if risk_level == "High":
                    st.error(f"🚨 Risk Level: {risk_level}")
                elif risk_level == "Medium":
                    st.warning(f"⚠️ Risk Level: {risk_level}")
                else:
                    st.success(f"✅ Risk Level: {risk_level}")
            
            with col4:
                adaptation_score = simulation_results['adaptation_potential']
                st.metric(
                    "Adaptation Potential",
                    f"{adaptation_score}/100",
                    "Resilience Score"
                )
            
            # Detailed impact analysis
            st.markdown("### 📊 Detailed Impact Analysis")
            
            # Create impact visualization
            fig_impact = create_impact_visualization(simulation_results)
            st.plotly_chart(fig_impact, use_container_width=True)
            
            # Factor contributions
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("### 🎯 Impact Factor Breakdown")
                factors = simulation_results['impact_factors']
                
                for factor, impact in factors.items():
                    if impact > 0:
                        st.write(f"📈 {factor}: +{impact:.1f}%")
                    elif impact < 0:
                        st.write(f"📉 {factor}: {impact:.1f}%")
                    else:
                        st.write(f"➖ {factor}: No change")
            
            with col2:
                st.markdown("### 🔄 Adaptation Strategies")
                strategies = simulation_results['adaptation_strategies']
                
                for strategy in strategies:
                    st.write(f"• {strategy}")
            
            # Temporal analysis
            st.markdown("### 📅 Yield Projection Over Time")
            
            temporal_data = simulate_temporal_changes(
                current_yield, temp_change, rainfall_change, crop_type
            )
            
            fig_temporal = create_temporal_projection(temporal_data)
            st.plotly_chart(fig_temporal, use_container_width=True)
            
            # Economic impact
            st.markdown("### 💰 Economic Impact Assessment")
            
            economic_impact = calculate_economic_impact(
                simulation_results, current_yield, cultivation_area
            )
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                revenue_impact = economic_impact['revenue_change']
                st.metric(
                    "Revenue Impact",
                    f"₹{revenue_impact:,.0f}",
                    f"{economic_impact['revenue_change_percent']:+.1f}%"
                )
            
            with col2:
                adaptation_cost = economic_impact['adaptation_cost']
                st.metric(
                    "Adaptation Investment",
                    f"₹{adaptation_cost:,.0f}",
                    "Recommended"
                )
            
            with col3:
                roi = economic_impact['adaptation_roi']
                st.metric(
                    "Adaptation ROI",
                    f"{roi:.1f}%",
                    "5-year projection"
                )
            
            # Regional comparison
            st.markdown("### 🗺️ Regional Climate Vulnerability")
            
            regional_data = get_regional_vulnerability(crop_type)
            
            fig_regional = px.bar(
                regional_data,
                x="Region",
                y="Vulnerability_Score",
                color="Vulnerability_Score",
                color_continuous_scale="RdYlGn_r",
                title="Climate Vulnerability by Region"
            )
            st.plotly_chart(fig_regional, use_container_width=True)

def get_predefined_scenario(scenario, time_horizon):
    """Get temperature and rainfall changes for predefined scenarios"""
    
    # Extract RCP scenario
    if "RCP 2.6" in scenario:
        base_temp_change = 1.5
        base_rainfall_change = 5
    elif "RCP 4.5" in scenario:
        base_temp_change = 2.5
        base_rainfall_change = -5
    elif "RCP 6.0" in scenario:
        base_temp_change = 3.5
        base_rainfall_change = -15
    else:  # RCP 8.5
        base_temp_change = 4.5
        base_rainfall_change = -25
    
    # Adjust based on time horizon
    time_multipliers = {
        "2030": 0.3,
        "2050": 0.6,
        "2080": 0.85,
        "2100": 1.0
    }
    
    horizon_key = time_horizon.split(" ")[0]
    multiplier = time_multipliers.get(horizon_key, 1.0)
    
    temp_change = base_temp_change * multiplier
    rainfall_change = base_rainfall_change * multiplier
    
    return temp_change, rainfall_change

def run_climate_simulation(crop_type, current_yield, cultivation_area, current_temp,
                          current_rainfall, growing_season, temp_change, rainfall_change,
                          co2_level, humidity_change, extreme_events, drought_risk):
    """Run comprehensive climate impact simulation"""
    
    # Calculate individual factor impacts
    impact_factors = {}
    
    # Temperature impact (crop-specific response curves)
    temp_impact = calculate_temperature_impact(crop_type, current_temp, temp_change)
    impact_factors['Temperature'] = temp_impact
    
    # Rainfall impact
    rainfall_impact = calculate_rainfall_impact(crop_type, rainfall_change)
    impact_factors['Rainfall'] = rainfall_impact
    
    # CO2 fertilization effect
    co2_impact = calculate_co2_impact(crop_type, co2_level)
    impact_factors['CO₂ Fertilization'] = co2_impact
    
    # Humidity impact
    humidity_impact = calculate_humidity_impact(humidity_change)
    impact_factors['Humidity'] = humidity_impact
    
    # Extreme weather impact
    extreme_impact = calculate_extreme_weather_impact(extreme_events, drought_risk)
    impact_factors['Extreme Weather'] = extreme_impact
    
    # Combined yield impact
    total_yield_change = sum(impact_factors.values())
    new_yield = current_yield * (1 + total_yield_change / 100)
    new_production = new_yield * cultivation_area
    production_change = new_production - (current_yield * cultivation_area)
    
    # Risk assessment
    risk_level = assess_climate_risk(total_yield_change, extreme_events, drought_risk)
    
    # Adaptation potential
    adaptation_score = calculate_adaptation_potential(crop_type, total_yield_change)
    
    # Adaptation strategies
    strategies = get_adaptation_strategies(crop_type, impact_factors, risk_level)
    
    return {
        'yield_change_percent': total_yield_change,
        'new_yield': new_yield,
        'new_production': new_production,
        'production_change': production_change,
        'impact_factors': impact_factors,
        'risk_assessment': risk_level,
        'adaptation_potential': adaptation_score,
        'adaptation_strategies': strategies
    }

def calculate_temperature_impact(crop_type, current_temp, temp_change):
    """Calculate temperature impact on crop yield"""
    
    # Crop-specific temperature response curves
    temp_responses = {
        "Wheat": {"optimal": 20, "tolerance": 5, "sensitivity": -2.5},
        "Rice": {"optimal": 28, "tolerance": 4, "sensitivity": -3.0},
        "Corn": {"optimal": 25, "tolerance": 6, "sensitivity": -2.0},
        "Soybean": {"optimal": 24, "tolerance": 5, "sensitivity": -2.2},
        "Cotton": {"optimal": 30, "tolerance": 7, "sensitivity": -1.8},
        "Tomato": {"optimal": 22, "tolerance": 4, "sensitivity": -3.5},
        "Potato": {"optimal": 18, "tolerance": 3, "sensitivity": -4.0}
    }
    
    response = temp_responses.get(crop_type, temp_responses["Wheat"])
    new_temp = current_temp + temp_change
    
    # Calculate deviation from optimal temperature
    temp_deviation = abs(new_temp - response["optimal"])
    
    if temp_deviation <= response["tolerance"]:
        # Within tolerance range
        impact = 0
    else:
        # Outside tolerance - yield reduction
        excess_deviation = temp_deviation - response["tolerance"]
        impact = excess_deviation * response["sensitivity"]
    
    # Heat stress bonus penalty for extreme temperatures
    if new_temp > 35:
        impact -= (new_temp - 35) * 2
    elif new_temp < 10:
        impact -= (10 - new_temp) * 1.5
    
    return max(-50, min(10, impact))  # Cap between -50% and +10%

def calculate_rainfall_impact(crop_type, rainfall_change_percent):
    """Calculate rainfall impact on crop yield"""
    
    # Crop water sensitivity
    water_sensitivity = {
        "Rice": 3.0,      # Highly sensitive to water changes
        "Cotton": 2.5,
        "Corn": 2.0,
        "Soybean": 1.8,
        "Tomato": 2.2,
        "Wheat": 1.5,
        "Potato": 1.7
    }
    
    sensitivity = water_sensitivity.get(crop_type, 2.0)
    
    # Non-linear response to rainfall changes
    if rainfall_change_percent > 0:
        # Increased rainfall - diminishing returns
        impact = min(rainfall_change_percent * 0.3, 15)
        # Penalty for excessive rainfall
        if rainfall_change_percent > 50:
            impact -= (rainfall_change_percent - 50) * 0.2
    else:
        # Decreased rainfall - more severe impact
        impact = rainfall_change_percent * sensitivity * 0.4
        # Additional penalty for severe drought
        if rainfall_change_percent < -30:
            impact *= 1.5
    
    return max(-40, min(15, impact))

def calculate_co2_impact(crop_type, co2_level):
    """Calculate CO2 fertilization effect"""
    
    # C3 vs C4 crops respond differently to CO2
    c3_crops = ["Wheat", "Rice", "Soybean", "Potato", "Tomato"]
    c4_crops = ["Corn", "Cotton"]
    
    baseline_co2 = 415  # Current atmospheric CO2
    co2_increase = (co2_level - baseline_co2) / baseline_co2
    
    if crop_type in c3_crops:
        # C3 crops benefit more from CO2 increase
        fertilization_effect = co2_increase * 25  # Up to 25% benefit
    else:
        # C4 crops benefit less
        fertilization_effect = co2_increase * 10  # Up to 10% benefit
    
    # Diminishing returns at high CO2 levels
    if co2_level > 600:
        fertilization_effect *= 0.7
    
    return max(0, min(20, fertilization_effect))

def calculate_humidity_impact(humidity_change):
    """Calculate humidity impact on crop yield"""
    
    # Moderate humidity changes generally have small impact
    if abs(humidity_change) <= 10:
        impact = 0
    elif humidity_change > 10:
        # High humidity can increase disease pressure
        impact = -(humidity_change - 10) * 0.3
    else:
        # Low humidity can cause water stress
        impact = (humidity_change + 10) * 0.2
    
    return max(-10, min(5, impact))

def calculate_extreme_weather_impact(extreme_events, drought_risk):
    """Calculate impact of extreme weather events"""
    
    # Extreme events cause direct yield losses
    extreme_impact = -(extreme_events - 3) * 2  # Base level is 3
    
    # Drought risk compounds the impact
    drought_impact = -(drought_risk - 4) * 1.5  # Base level is 4
    
    total_impact = extreme_impact + drought_impact
    
    return max(-25, min(0, total_impact))

def assess_climate_risk(yield_change, extreme_events, drought_risk):
    """Assess overall climate risk level"""
    
    if yield_change < -20 or extreme_events > 7 or drought_risk > 7:
        return "High"
    elif yield_change < -10 or extreme_events > 5 or drought_risk > 5:
        return "Medium"
    else:
        return "Low"

def calculate_adaptation_potential(crop_type, yield_change):
    """Calculate adaptation potential score"""
    
    # Base adaptation potential by crop
    base_potential = {
        "Wheat": 70, "Rice": 60, "Corn": 75, "Soybean": 80,
        "Cotton": 65, "Tomato": 85, "Potato": 75
    }
    
    potential = base_potential.get(crop_type, 70)
    
    # Adjust based on severity of impact
    if yield_change < -30:
        potential -= 20
    elif yield_change < -15:
        potential -= 10
    elif yield_change > 0:
        potential += 5
    
    return max(30, min(100, potential))

def get_adaptation_strategies(crop_type, impact_factors, risk_level):
    """Get crop and impact-specific adaptation strategies"""
    
    strategies = []
    
    # Temperature-based strategies
    if impact_factors.get('Temperature', 0) < -5:
        strategies.extend([
            "Shift planting dates to avoid temperature stress",
            "Use heat/cold tolerant crop varieties",
            "Implement shade nets or greenhouse cultivation"
        ])
    
    # Rainfall-based strategies
    if impact_factors.get('Rainfall', 0) < -5:
        strategies.extend([
            "Install efficient irrigation systems (drip/sprinkler)",
            "Implement rainwater harvesting",
            "Use drought-resistant crop varieties"
        ])
    elif impact_factors.get('Rainfall', 0) > 10:
        strategies.extend([
            "Improve field drainage systems",
            "Use raised bed cultivation",
            "Plant flood-tolerant varieties"
        ])
    
    # Extreme weather strategies
    if impact_factors.get('Extreme Weather', 0) < -5:
        strategies.extend([
            "Diversify crop portfolio to spread risk",
            "Invest in crop insurance",
            "Build climate-resilient storage facilities"
        ])
    
    # Crop-specific strategies
    crop_strategies = {
        "Rice": ["Adopt alternate wetting and drying", "Use submergence-tolerant varieties"],
        "Wheat": ["Use conservation agriculture practices", "Adopt zero-tillage farming"],
        "Cotton": ["Implement integrated pest management", "Use Bt cotton varieties"],
        "Corn": ["Practice crop rotation", "Use nitrogen-efficient varieties"]
    }
    
    if crop_type in crop_strategies:
        strategies.extend(crop_strategies[crop_type])
    
    # General resilience strategies
    strategies.extend([
        "Improve soil health through organic matter addition",
        "Use precision agriculture technologies",
        "Implement early warning systems"
    ])
    
    return strategies[:8]  # Return top 8 strategies

def create_impact_visualization(simulation_results):
    """Create comprehensive impact visualization"""
    
    factors = list(simulation_results['impact_factors'].keys())
    impacts = list(simulation_results['impact_factors'].values())
    colors = ['green' if x > 0 else 'red' if x < 0 else 'gray' for x in impacts]
    
    fig = go.Figure(data=[
        go.Bar(
            x=factors,
            y=impacts,
            marker_color=colors,
            text=[f"{x:+.1f}%" for x in impacts],
            textposition='auto'
        )
    ])
    
    fig.update_layout(
        title="Climate Impact Factors on Crop Yield",
        xaxis_title="Climate Factors",
        yaxis_title="Yield Impact (%)",
        showlegend=False
    )
    
    # Add horizontal line at zero
    fig.add_hline(y=0, line_dash="dash", line_color="black")
    
    return fig

def simulate_temporal_changes(current_yield, temp_change, rainfall_change, crop_type):
    """Simulate yield changes over time"""
    
    years = list(range(2025, 2101, 5))  # Every 5 years until 2100
    yields = []
    
    for i, year in enumerate(years):
        # Progressive climate change
        progress_factor = i / len(years)
        year_temp_change = temp_change * progress_factor
        year_rainfall_change = rainfall_change * progress_factor
        
        # Calculate yield impact
        temp_impact = calculate_temperature_impact(crop_type, 25, year_temp_change)
        rainfall_impact = calculate_rainfall_impact(crop_type, year_rainfall_change)
        
        total_impact = temp_impact + rainfall_impact
        year_yield = current_yield * (1 + total_impact / 100)
        yields.append(year_yield)
    
    return {"years": years, "yields": yields}

def create_temporal_projection(temporal_data):
    """Create temporal yield projection chart"""
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=temporal_data["years"],
        y=temporal_data["yields"],
        mode='lines+markers',
        name='Projected Yield',
        line=dict(color='blue', width=3),
        marker=dict(size=6)
    ))
    
    fig.update_layout(
        title="Long-term Yield Projection Under Climate Change",
        xaxis_title="Year",
        yaxis_title="Yield (tons/hectare)",
        hovermode='x unified'
    )
    
    return fig

def calculate_economic_impact(simulation_results, current_yield, cultivation_area):
    """Calculate economic impact of climate change"""
    
    # Assume average crop price
    price_per_ton = 25000  # ₹25,000 per ton
    
    # Current revenue
    current_revenue = current_yield * cultivation_area * price_per_ton
    
    # New revenue
    new_revenue = simulation_results['new_yield'] * cultivation_area * price_per_ton
    
    # Revenue change
    revenue_change = new_revenue - current_revenue
    revenue_change_percent = (revenue_change / current_revenue) * 100
    
    # Adaptation cost (estimated based on strategies needed)
    risk_level = simulation_results['risk_assessment']
    adaptation_cost_per_ha = {
        "Low": 10000,
        "Medium": 25000,
        "High": 50000
    }
    
    adaptation_cost = adaptation_cost_per_ha.get(risk_level, 25000) * cultivation_area
    
    # Calculate ROI of adaptation (assume 20% yield protection)
    protected_yield = current_yield * 0.2 * cultivation_area * price_per_ton
    adaptation_roi = (protected_yield / adaptation_cost) * 100 if adaptation_cost > 0 else 0
    
    return {
        "revenue_change": revenue_change,
        "revenue_change_percent": revenue_change_percent,
        "adaptation_cost": adaptation_cost,
        "adaptation_roi": adaptation_roi
    }

def get_regional_vulnerability(crop_type):
    """Get regional climate vulnerability data"""
    
    # Sample regional vulnerability data
    regions = [
        "North India", "Central India", "South India", 
        "East India", "West India", "Northeast India"
    ]
    
    # Vulnerability scores (higher = more vulnerable)
    vulnerability_scores = [65, 75, 55, 70, 60, 80]
    
    return pd.DataFrame({
        "Region": regions,
        "Vulnerability_Score": vulnerability_scores
    })
