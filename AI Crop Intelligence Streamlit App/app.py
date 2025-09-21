import streamlit as st
import sys
import os

# Add modules to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'modules'))
sys.path.append(os.path.join(os.path.dirname(__file__), 'utils'))

from modules import (
    disease_detection, cure_recommendation, growth_prediction,
    yield_forecasting, price_prediction, profit_calculator,
    climate_simulation, fertilizer_irrigation, sustainability_score,
    voice_assistant, geo_integration, crop_recommendation
)

# Configure page
st.set_page_config(
    page_title="Advanced Crop Intelligence System",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded"
)

def main():
    st.title("🌾 Advanced Crop Intelligence System")
    st.markdown("### Comprehensive AI-Powered Smart Farming Platform")
    
    # Sidebar navigation
    st.sidebar.title("Navigation")
    st.sidebar.markdown("---")
    
    modules = {
        "🏠 Home": "home",
        "🔍 Crop Disease Detection": "disease_detection",
        "💊 Cure Recommendation": "cure_recommendation", 
        "🌱 Growth Stage Prediction": "growth_prediction",
        "📈 Yield Forecasting": "yield_forecasting",
        "💰 Market Price Prediction": "price_prediction",
        "🧮 Profit Calculator": "profit_calculator",
        "🌡️ Climate Impact Simulation": "climate_simulation",
        "🧪 Smart Fertilizer & Irrigation": "fertilizer_irrigation",
        "♻️ Sustainability Score": "sustainability_score",
        "🗣️ Voice Assistant": "voice_assistant",
        "🗺️ Geo-location Integration": "geo_integration",
        "🌾 Crop Recommendation": "crop_recommendation"
    }
    
    selected_module = st.sidebar.selectbox(
        "Select Module:",
        list(modules.keys()),
        index=0
    )
    
    st.sidebar.markdown("---")
    st.sidebar.info(
        "🌱 This comprehensive platform provides AI-powered insights for smart farming decisions."
    )
    
    # Module routing
    module_key = modules[selected_module]
    
    if module_key == "home":
        show_home()
    elif module_key == "disease_detection":
        disease_detection.show()
    elif module_key == "cure_recommendation":
        cure_recommendation.show()
    elif module_key == "growth_prediction":
        growth_prediction.show()
    elif module_key == "yield_forecasting":
        yield_forecasting.show()
    elif module_key == "price_prediction":
        price_prediction.show()
    elif module_key == "profit_calculator":
        profit_calculator.show()
    elif module_key == "climate_simulation":
        climate_simulation.show()
    elif module_key == "fertilizer_irrigation":
        fertilizer_irrigation.show()
    elif module_key == "sustainability_score":
        sustainability_score.show()
    elif module_key == "voice_assistant":
        voice_assistant.show()
    elif module_key == "geo_integration":
        geo_integration.show()
    elif module_key == "crop_recommendation":
        print("Debug: Calling crop_recommendation.show()")
        crop_recommendation.show()

def show_home():
    st.markdown("## Welcome to the Advanced Crop Intelligence System")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        ### 🎯 Core AI Modules
        - **Disease Detection**: CNN-based leaf analysis
        - **Cure Recommendation**: Smart treatment suggestions
        - **Growth Prediction**: Satellite + weather data analysis
        - **Yield Forecasting**: ML-powered production estimates
        - **Price Prediction**: Market trend analysis
        """)
        
    with col2:
        st.markdown("""
        ### 🚀 Advanced Features
        - **Profit Calculator**: ROI optimization
        - **Climate Simulation**: Impact modeling
        - **Smart Irrigation**: Resource optimization
        - **Sustainability Score**: Eco-friendly farming
        - **Voice Assistant**: Multi-language support
        - **Geo-Integration**: Location-based insights
        """)
    
    st.markdown("---")
    
    # Quick stats dashboard
    st.markdown("### 📊 Platform Overview")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("AI Modules", "12", "Integrated")
    with col2:
        st.metric("Languages", "3", "Telugu, Hindi, English")
    with col3:
        st.metric("Data Sources", "Multiple", "Satellite, Weather, Market")
    with col4:
        st.metric("Accuracy", "95%+", "Disease Detection")
    
    st.markdown("---")
    
    st.info("""
    **Getting Started:**
    1. Select any module from the sidebar
    2. Upload your data or images as required
    3. Get AI-powered insights and recommendations
    4. Use voice assistant for multi-language support
    """)

if __name__ == "__main__":
    main()
