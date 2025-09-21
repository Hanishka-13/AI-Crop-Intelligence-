import streamlit as st
import json
import os

def show():
    st.header("💊 Cure Recommendation Engine")
    st.markdown("Get targeted treatment recommendations for crop diseases")
    
    # Disease selection
    col1, col2 = st.columns(2)
    
    with col1:
        crop_type = st.selectbox(
            "Select Crop Type:",
            ["Tomato", "Potato", "Corn", "Rice", "Wheat", "Cotton", "Soybean", "Pepper"]
        )
    
    with col2:
        disease = st.selectbox(
            "Select Disease:",
            ["Leaf Spot", "Bacterial Blight", "Powdery Mildew", "Rust", "Mosaic Virus", 
             "Downy Mildew", "Anthracnose", "Root Rot", "Wilt", "Black Rot"]
        )
    
    severity = st.select_slider(
        "Disease Severity:",
        options=["Mild", "Moderate", "Severe"],
        value="Moderate"
    )
    
    # Environmental conditions
    st.markdown("### 🌤️ Current Conditions")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        temperature = st.number_input("Temperature (°C)", min_value=0, max_value=50, value=25)
    with col2:
        humidity = st.number_input("Humidity (%)", min_value=0, max_value=100, value=60)
    with col3:
        rainfall = st.number_input("Recent Rainfall (mm)", min_value=0, max_value=500, value=10)
    
    if st.button("🔍 Get Recommendations", type="primary"):
        with st.spinner("Generating recommendations..."):
            recommendations = get_treatment_recommendations(crop_type, disease, severity, temperature, humidity, rainfall)
            
            st.success("Treatment recommendations generated!")
            
            # Display recommendations
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("### 🌿 Organic Treatments")
                for i, treatment in enumerate(recommendations['organic'], 1):
                    with st.expander(f"{i}. {treatment['name']}"):
                        st.write(f"**Method:** {treatment['method']}")
                        st.write(f"**Application:** {treatment['application']}")
                        st.write(f"**Frequency:** {treatment['frequency']}")
                        st.write(f"**Effectiveness:** {treatment['effectiveness']}")
            
            with col2:
                st.markdown("### 🧪 Chemical Treatments")
                for i, treatment in enumerate(recommendations['chemical'], 1):
                    with st.expander(f"{i}. {treatment['name']}"):
                        st.write(f"**Active Ingredient:** {treatment['active_ingredient']}")
                        st.write(f"**Dosage:** {treatment['dosage']}")
                        st.write(f"**Application:** {treatment['application']}")
                        st.write(f"**Safety Period:** {treatment['safety_period']}")
            
            # Prevention measures
            st.markdown("### 🛡️ Prevention Measures")
            for measure in recommendations['prevention']:
                st.write(f"• {measure}")
            
            # Timeline
            st.markdown("### 📅 Treatment Timeline")
            for day, action in recommendations['timeline'].items():
                st.write(f"**{day}:** {action}")

def get_treatment_recommendations(crop_type, disease, severity, temperature, humidity, rainfall):
    """Generate treatment recommendations based on input parameters"""
    
    # Load treatment database
    treatments_db = load_treatments_database()
    
    # Get base recommendations
    base_recommendations = treatments_db.get(disease, treatments_db['default'])
    
    # Adjust recommendations based on severity and conditions
    organic_treatments = []
    chemical_treatments = []
    
    if severity == "Mild":
        # Prefer organic treatments for mild cases
        organic_treatments = base_recommendations['organic'][:2]
        chemical_treatments = base_recommendations['chemical'][:1]
    elif severity == "Moderate":
        organic_treatments = base_recommendations['organic']
        chemical_treatments = base_recommendations['chemical'][:2]
    else:  # Severe
        organic_treatments = base_recommendations['organic'][:1]
        chemical_treatments = base_recommendations['chemical']
    
    # Environmental adjustments
    prevention_measures = base_recommendations['prevention'].copy()
    
    if humidity > 80:
        prevention_measures.append("Improve air circulation to reduce humidity")
    if rainfall > 50:
        prevention_measures.append("Ensure proper drainage to prevent waterlogging")
    if temperature > 30:
        prevention_measures.append("Provide shade during peak heat hours")
    
    # Generate timeline
    timeline = generate_treatment_timeline(severity)
    
    return {
        'organic': organic_treatments,
        'chemical': chemical_treatments,
        'prevention': prevention_measures,
        'timeline': timeline
    }

def load_treatments_database():
    """Load treatments database"""
    
    # In a real implementation, this would load from a JSON file
    # For now, return a comprehensive treatments database
    
    return {
        'Leaf Spot': {
            'organic': [
                {
                    'name': 'Neem Oil Spray',
                    'method': 'Mix 2 tbsp neem oil with 1 gallon water',
                    'application': 'Spray on affected areas, early morning or evening',
                    'frequency': 'Every 7-10 days',
                    'effectiveness': '85%'
                },
                {
                    'name': 'Baking Soda Solution',
                    'method': 'Mix 1 tsp baking soda + 1 tsp liquid soap in 1 quart water',
                    'application': 'Spray on leaves until solution drips off',
                    'frequency': 'Weekly',
                    'effectiveness': '75%'
                },
                {
                    'name': 'Copper Soap Fungicide',
                    'method': 'Dilute as per manufacturer instructions',
                    'application': 'Apply as foliar spray',
                    'frequency': 'Bi-weekly',
                    'effectiveness': '90%'
                }
            ],
            'chemical': [
                {
                    'name': 'Mancozeb Fungicide',
                    'active_ingredient': 'Mancozeb 75% WP',
                    'dosage': '2-3 g/L water',
                    'application': 'Foliar spray covering all plant parts',
                    'safety_period': '14 days before harvest'
                },
                {
                    'name': 'Chlorothalonil',
                    'active_ingredient': 'Chlorothalonil 75% WP',
                    'dosage': '2 g/L water',
                    'application': 'Spray at first sign of disease',
                    'safety_period': '21 days before harvest'
                }
            ],
            'prevention': [
                'Remove fallen leaves and debris',
                'Ensure proper plant spacing for air circulation',
                'Water at soil level to avoid wetting leaves',
                'Apply mulch to prevent soil splash',
                'Rotate crops annually'
            ]
        },
        'default': {
            'organic': [
                {
                    'name': 'General Organic Spray',
                    'method': 'Mix compost tea with neem oil',
                    'application': 'Weekly foliar application',
                    'frequency': 'Weekly',
                    'effectiveness': '70%'
                }
            ],
            'chemical': [
                {
                    'name': 'Broad Spectrum Fungicide',
                    'active_ingredient': 'Multi-component',
                    'dosage': 'As per label',
                    'application': 'Follow manufacturer guidelines',
                    'safety_period': '14-21 days'
                }
            ],
            'prevention': [
                'Maintain good garden hygiene',
                'Ensure proper plant nutrition',
                'Monitor regularly for early detection'
            ]
        }
    }

def generate_treatment_timeline(severity):
    """Generate treatment timeline based on severity"""
    
    if severity == "Mild":
        return {
            "Day 1": "Apply organic treatment, remove affected leaves",
            "Day 3": "Monitor progress, ensure proper watering",
            "Day 7": "Second organic treatment application",
            "Day 14": "Evaluate improvement, continue if needed",
            "Day 21": "Final assessment and prevention measures"
        }
    elif severity == "Moderate":
        return {
            "Day 1": "Apply chemical treatment + remove affected parts",
            "Day 3": "Supplement with organic treatment",
            "Day 7": "Second chemical application",
            "Day 10": "Monitor and apply organic spray",
            "Day 14": "Third treatment if needed",
            "Day 21": "Evaluate and switch to prevention mode"
        }
    else:  # Severe
        return {
            "Day 1": "Immediate chemical treatment + quarantine",
            "Day 3": "Second chemical application",
            "Day 5": "Assess progress, intensive care",
            "Day 7": "Third treatment, remove severely affected plants",
            "Day 10": "Continue treatment, improve conditions",
            "Day 14": "Evaluate recovery and adjust plan",
            "Day 21": "Long-term management strategy"
        }
