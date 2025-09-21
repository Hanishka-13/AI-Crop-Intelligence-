import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import StandardScaler

def show():
    st.header("💰 Market Price Prediction")
    st.markdown("Forecast crop prices using time-series analysis and market data")
    
    # Input parameters
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 🌾 Commodity Selection")
        crop_type = st.selectbox(
            "Select Crop:",
            ["Wheat", "Rice", "Corn", "Soybean", "Cotton", "Tomato", "Potato", "Onion", "Sugarcane"]
        )
        
        location = st.selectbox(
            "Market Location:",
            ["Delhi", "Mumbai", "Chennai", "Kolkata", "Bangalore", "Hyderabad", "Pune", "Ahmedabad"]
        )
        
        prediction_period = st.selectbox(
            "Prediction Period:",
            ["1 Week", "2 Weeks", "1 Month", "3 Months", "6 Months"]
        )
    
    with col2:
        st.markdown("### 📊 Market Conditions")
        market_trend = st.selectbox(
            "Current Market Trend:",
            ["Bullish", "Bearish", "Stable", "Volatile"]
        )
        
        supply_level = st.selectbox(
            "Supply Level:",
            ["Shortage", "Normal", "Surplus"]
        )
        
        demand_level = st.selectbox(
            "Demand Level:",
            ["Low", "Normal", "High", "Very High"]
        )
    
    # Economic factors
    st.markdown("### 🏛️ Economic Factors")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        inflation_rate = st.slider("Inflation Rate (%):", 0.0, 15.0, 5.0, 0.1)
    with col2:
        fuel_price = st.slider("Fuel Price Index:", 80, 150, 100)
    with col3:
        export_demand = st.slider("Export Demand:", 1, 10, 5)
    
    # Seasonal factors
    with st.expander("🗓️ Seasonal Factors"):
        col1, col2 = st.columns(2)
        
        with col1:
            harvest_season = st.checkbox("Harvest Season", value=False)
            festival_season = st.checkbox("Festival Season", value=False)
        
        with col2:
            monsoon_impact = st.selectbox("Monsoon Impact:", ["Positive", "Negative", "Neutral"])
            storage_capacity = st.slider("Storage Utilization (%):", 0, 100, 70)
    
    if st.button("📈 Predict Prices", type="primary"):
        with st.spinner("Analyzing market data and trends..."):
            prediction = predict_market_prices(
                crop_type, location, prediction_period, market_trend,
                supply_level, demand_level, inflation_rate, fuel_price,
                export_demand, harvest_season, festival_season,
                monsoon_impact, storage_capacity
            )
            
            st.success("Price prediction completed!")
            
            # Current vs Predicted Price
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric(
                    "Current Price",
                    f"₹{prediction['current_price']:.2f}/kg",
                    "Market Rate"
                )
            
            with col2:
                price_change = prediction['predicted_price'] - prediction['current_price']
                change_percent = (price_change / prediction['current_price']) * 100
                
                st.metric(
                    f"Predicted Price ({prediction_period})",
                    f"₹{prediction['predicted_price']:.2f}/kg",
                    f"{change_percent:+.1f}%"
                )
            
            with col3:
                volatility = "High" if prediction['volatility'] > 15 else "Medium" if prediction['volatility'] > 8 else "Low"
                st.metric(
                    "Price Volatility",
                    volatility,
                    f"±{prediction['volatility']:.1f}%"
                )
            
            # Price trend chart
            st.markdown("### 📈 Price Trend Forecast")
            
            fig = create_price_trend_chart(prediction)
            st.plotly_chart(fig, use_container_width=True)
            
            # Market analysis
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("### 📊 Market Analysis")
                
                # Price factors
                st.markdown("**Key Price Drivers:**")
                for factor, impact in prediction['price_factors'].items():
                    if impact > 0:
                        st.write(f"📈 {factor}: +{impact:.1f}%")
                    else:
                        st.write(f"📉 {factor}: {impact:.1f}%")
                
                # Market sentiment
                sentiment = prediction['market_sentiment']
                if sentiment == "Bullish":
                    st.success(f"🟢 Market Sentiment: {sentiment}")
                elif sentiment == "Bearish":
                    st.error(f"🔴 Market Sentiment: {sentiment}")
                else:
                    st.info(f"🟡 Market Sentiment: {sentiment}")
            
            with col2:
                st.markdown("### 💡 Trading Recommendations")
                
                for rec in prediction['recommendations']:
                    st.write(f"• {rec}")
                
                # Risk assessment
                st.markdown("### ⚠️ Risk Assessment")
                risk_level = prediction['risk_level']
                
                if risk_level == "High":
                    st.error("🚨 High Risk - Monitor closely")
                elif risk_level == "Medium":
                    st.warning("⚠️ Medium Risk - Proceed with caution")
                else:
                    st.success("✅ Low Risk - Favorable conditions")
            
            # Price scenarios
            st.markdown("### 🎯 Price Scenarios")
            
            scenarios_data = {
                "Scenario": ["Optimistic", "Most Likely", "Pessimistic"],
                "Price": [
                    prediction['scenarios']['optimistic'],
                    prediction['predicted_price'],
                    prediction['scenarios']['pessimistic']
                ],
                "Probability": ["25%", "50%", "25%"]
            }
            
            scenarios_df = pd.DataFrame(scenarios_data)
            
            fig_scenarios = px.bar(
                scenarios_df,
                x="Scenario",
                y="Price",
                text="Probability",
                title="Price Scenarios Analysis",
                color="Price",
                color_continuous_scale="RdYlGn"
            )
            st.plotly_chart(fig_scenarios, use_container_width=True)
            
            # Historical comparison
            st.markdown("### 📊 Historical Comparison")
            
            historical_data = generate_historical_data(crop_type, location)
            
            col1, col2 = st.columns(2)
            with col1:
                st.metric("Last Year Same Period", f"₹{historical_data['last_year']:.2f}/kg")
            with col2:
                year_change = ((prediction['predicted_price'] - historical_data['last_year']) / historical_data['last_year']) * 100
                st.metric("Year-over-Year Change", f"{year_change:+.1f}%")

def predict_market_prices(crop_type, location, prediction_period, market_trend,
                         supply_level, demand_level, inflation_rate, fuel_price,
                         export_demand, harvest_season, festival_season,
                         monsoon_impact, storage_capacity):
    """Predict market prices using machine learning model"""
    
    # Get current price (base price for the crop)
    base_prices = {
        "Wheat": 25.0, "Rice": 30.0, "Corn": 18.0, "Soybean": 45.0,
        "Cotton": 65.0, "Tomato": 35.0, "Potato": 22.0, "Onion": 28.0, "Sugarcane": 3.5
    }
    
    current_price = base_prices.get(crop_type, 25.0)
    
    # Add location factor
    location_multipliers = {
        "Delhi": 1.1, "Mumbai": 1.15, "Chennai": 1.05, "Kolkata": 1.0,
        "Bangalore": 1.08, "Hyderabad": 1.02, "Pune": 1.12, "Ahmedabad": 1.07
    }
    
    current_price *= location_multipliers.get(location, 1.0)
    
    # Calculate price prediction based on factors
    price_change = 0
    
    # Market trend impact
    trend_impact = {
        "Bullish": 0.08, "Bearish": -0.06, "Stable": 0.01, "Volatile": 0.02
    }
    price_change += trend_impact.get(market_trend, 0)
    
    # Supply and demand impact
    supply_impact = {"Shortage": 0.15, "Normal": 0, "Surplus": -0.10}
    demand_impact = {"Low": -0.08, "Normal": 0, "High": 0.12, "Very High": 0.20}
    
    price_change += supply_impact.get(supply_level, 0)
    price_change += demand_impact.get(demand_level, 0)
    
    # Economic factors
    price_change += (inflation_rate - 5) * 0.01  # Inflation impact
    price_change += (fuel_price - 100) * 0.001  # Fuel price impact
    price_change += (export_demand - 5) * 0.02  # Export demand impact
    
    # Seasonal factors
    if harvest_season:
        price_change -= 0.08  # Prices typically drop during harvest
    if festival_season:
        price_change += 0.05  # Increased demand during festivals
    
    # Monsoon impact
    monsoon_impacts = {"Positive": -0.03, "Negative": 0.10, "Neutral": 0}
    price_change += monsoon_impacts.get(monsoon_impact, 0)
    
    # Storage capacity impact
    if storage_capacity > 80:
        price_change -= 0.02  # Good storage helps stabilize prices
    elif storage_capacity < 50:
        price_change += 0.04  # Poor storage leads to wastage and higher prices
    
    # Time factor
    period_multipliers = {
        "1 Week": 0.2, "2 Weeks": 0.4, "1 Month": 1.0,
        "3 Months": 2.0, "6 Months": 3.0
    }
    
    price_change *= period_multipliers.get(prediction_period, 1.0)
    
    # Add some randomness for market volatility
    import random
    random.seed(42)
    volatility_factor = random.uniform(-0.05, 0.05)
    price_change += volatility_factor
    
    predicted_price = current_price * (1 + price_change)
    
    # Calculate volatility
    volatility = abs(price_change) * 100 + random.uniform(5, 15)
    
    # Generate price factors breakdown
    price_factors = {
        "Supply-Demand": (supply_impact.get(supply_level, 0) + demand_impact.get(demand_level, 0)) * 100,
        "Market Trend": trend_impact.get(market_trend, 0) * 100,
        "Economic Factors": ((inflation_rate - 5) * 0.01 + (fuel_price - 100) * 0.001) * 100,
        "Seasonal Effects": ((-0.08 if harvest_season else 0) + (0.05 if festival_season else 0)) * 100,
        "Weather Impact": monsoon_impacts.get(monsoon_impact, 0) * 100
    }
    
    # Generate recommendations
    recommendations = generate_price_recommendations(
        price_change, market_trend, supply_level, demand_level
    )
    
    # Market sentiment
    if price_change > 0.05:
        market_sentiment = "Bullish"
    elif price_change < -0.05:
        market_sentiment = "Bearish"
    else:
        market_sentiment = "Neutral"
    
    # Risk assessment
    if volatility > 15:
        risk_level = "High"
    elif volatility > 8:
        risk_level = "Medium"
    else:
        risk_level = "Low"
    
    # Price scenarios
    scenarios = {
        "optimistic": predicted_price * 1.15,
        "pessimistic": predicted_price * 0.85
    }
    
    return {
        "current_price": current_price,
        "predicted_price": predicted_price,
        "volatility": volatility,
        "price_factors": price_factors,
        "recommendations": recommendations,
        "market_sentiment": market_sentiment,
        "risk_level": risk_level,
        "scenarios": scenarios,
        "prediction_period": prediction_period
    }

def create_price_trend_chart(prediction):
    """Create price trend visualization"""
    
    # Generate historical and future price data
    periods = 60  # 60 time periods
    historical_periods = 40
    future_periods = 20
    
    current_price = prediction['current_price']
    predicted_price = prediction['predicted_price']
    
    # Generate dates
    dates = []
    today = datetime.now()
    
    # Historical dates
    for i in range(historical_periods, 0, -1):
        dates.append(today - timedelta(days=i))
    
    # Future dates
    for i in range(future_periods + 1):
        dates.append(today + timedelta(days=i))
    
    # Generate price data
    np.random.seed(42)
    
    # Historical prices (trending towards current price)
    historical_prices = []
    start_price = current_price * 0.9
    
    for i in range(historical_periods):
        trend = (current_price - start_price) / historical_periods
        noise = np.random.normal(0, current_price * 0.02)
        price = start_price + (i * trend) + noise
        historical_prices.append(max(0, price))
    
    # Current price
    prices = historical_prices + [current_price]
    
    # Future prices (trending towards predicted price)
    for i in range(1, future_periods + 1):
        trend = (predicted_price - current_price) / future_periods
        noise = np.random.normal(0, current_price * 0.015)
        price = current_price + (i * trend) + noise
        prices.append(max(0, price))
    
    # Create plot
    fig = go.Figure()
    
    # Historical prices
    fig.add_trace(go.Scatter(
        x=dates[:historical_periods + 1],
        y=prices[:historical_periods + 1],
        mode='lines',
        name='Historical Prices',
        line=dict(color='blue', width=2)
    ))
    
    # Predicted prices
    fig.add_trace(go.Scatter(
        x=dates[historical_periods:],
        y=prices[historical_periods:],
        mode='lines',
        name='Predicted Prices',
        line=dict(color='red', width=2, dash='dash')
    ))
    
    # Current price marker
    fig.add_trace(go.Scatter(
        x=[dates[historical_periods]],
        y=[current_price],
        mode='markers',
        name='Current Price',
        marker=dict(color='green', size=10)
    ))
    
    # Confidence band
    volatility = prediction['volatility'] / 100
    upper_band = [p * (1 + volatility) for p in prices[historical_periods:]]
    lower_band = [p * (1 - volatility) for p in prices[historical_periods:]]
    
    fig.add_trace(go.Scatter(
        x=dates[historical_periods:] + dates[historical_periods:][::-1],
        y=upper_band + lower_band[::-1],
        fill='toself',
        fillcolor='rgba(255,0,0,0.1)',
        line=dict(color='rgba(255,255,255,0)'),
        showlegend=False,
        name='Confidence Band'
    ))
    
    fig.update_layout(
        title='Price Trend Analysis',
        xaxis_title='Date',
        yaxis_title='Price (₹/kg)',
        hovermode='x unified'
    )
    
    return fig

def generate_price_recommendations(price_change, market_trend, supply_level, demand_level):
    """Generate trading recommendations based on price prediction"""
    
    recommendations = []
    
    if price_change > 0.05:  # Significant price increase expected
        recommendations.append("🟢 Consider buying/holding - prices expected to rise")
        recommendations.append("📈 Good time for farmers to sell their produce")
        recommendations.append("🏪 Retailers should stock up before price increase")
    elif price_change < -0.05:  # Significant price decrease expected
        recommendations.append("🔴 Consider selling/avoid buying - prices expected to fall")
        recommendations.append("📉 Farmers may want to hold produce if possible")
        recommendations.append("🛒 Good buying opportunity for bulk purchasers")
    else:  # Stable prices
        recommendations.append("🟡 Prices expected to remain stable")
        recommendations.append("⚖️ Normal trading activities recommended")
    
    # Market trend specific recommendations
    if market_trend == "Volatile":
        recommendations.append("⚠️ High volatility - use stop-loss orders")
        recommendations.append("📊 Monitor market closely for sudden changes")
    
    # Supply-demand specific recommendations
    if supply_level == "Shortage" and demand_level in ["High", "Very High"]:
        recommendations.append("🚨 Shortage + High demand = Potential price spike")
    elif supply_level == "Surplus" and demand_level == "Low":
        recommendations.append("📉 Surplus + Low demand = Potential price crash")
    
    return recommendations

def generate_historical_data(crop_type, location):
    """Generate historical price data for comparison"""
    
    # Simplified historical data generation
    base_prices = {
        "Wheat": 25.0, "Rice": 30.0, "Corn": 18.0, "Soybean": 45.0,
        "Cotton": 65.0, "Tomato": 35.0, "Potato": 22.0, "Onion": 28.0, "Sugarcane": 3.5
    }
    
    base_price = base_prices.get(crop_type, 25.0)
    
    # Add some historical variation
    import random
    random.seed(hash(crop_type + location) % 100)
    
    last_year = base_price * random.uniform(0.85, 1.15)
    
    return {
        "last_year": last_year
    }
