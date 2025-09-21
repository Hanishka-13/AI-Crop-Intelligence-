import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px

def show():
    st.header("♻️ Sustainability Score Calculator")
    st.markdown("Calculate your eco-friendly farming index (0-100) to measure sustainable practices")
    
    # Farm information
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 🌾 Farm Details")
        farm_size = st.number_input(
            "Farm Size (hectares):",
            min_value=0.1, max_value=1000.0, value=5.0, step=0.1
        )
        
        farming_type = st.selectbox(
            "Farming Type:",
            ["Conventional", "Organic", "Integrated", "Biodynamic", "Permaculture"]
        )
        
        crop_diversity = st.slider(
            "Number of Crop Types Grown:",
            1, 20, 3
        )
    
    with col2:
        st.markdown("### 🗺️ Location & Climate")
        location = st.selectbox(
            "Region:",
            ["North India", "Central India", "South India", "East India", "West India", "Northeast India"]
        )
        
        climate_zone = st.selectbox(
            "Climate Zone:",
            ["Arid", "Semi-arid", "Tropical", "Subtropical", "Temperate", "Coastal"]
        )
        
        water_stress_level = st.selectbox(
            "Water Stress Level:",
            ["Low", "Moderate", "High", "Severe"]
        )
    
    # Soil management practices
    st.markdown("### 🌱 Soil Management Practices")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        soil_testing = st.selectbox("Soil Testing Frequency:", ["Never", "Rarely", "Annually", "Bi-annually", "Seasonally"])
        organic_matter = st.slider("Soil Organic Matter (%):", 0.5, 8.0, 2.5, 0.1)
        erosion_control = st.multiselect(
            "Erosion Control Measures:",
            ["Contour farming", "Terracing", "Cover crops", "Windbreaks", "Buffer strips"]
        )
    
    with col2:
        tillage_practice = st.selectbox("Tillage Practice:", ["Conventional tillage", "Reduced tillage", "No-till", "Strip-till"])
        crop_rotation = st.selectbox("Crop Rotation:", ["No rotation", "2-year cycle", "3-year cycle", "4+ year cycle"])
        cover_crops = st.selectbox("Cover Crop Usage:", ["Never", "Occasionally", "Regularly", "Always"])
    
    with col3:
        composting = st.selectbox("Composting Practice:", ["None", "Small scale", "Farm-wide", "Commercial level"])
        green_manure = st.selectbox("Green Manure Usage:", ["Never", "Occasionally", "Regularly", "Extensively"])
        soil_carbon = st.slider("Estimated Soil Carbon Sequestration (tons CO₂/ha/year):", 0.0, 5.0, 1.0, 0.1)
    
    # Water management
    st.markdown("### 💧 Water Management")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        irrigation_type = st.selectbox(
            "Irrigation System:",
            ["Flood irrigation", "Furrow irrigation", "Sprinkler", "Drip irrigation", "Micro-sprinkler", "Rainwater dependent"]
        )
        water_efficiency = st.slider("Water Use Efficiency (%):", 30, 95, 70)
        rainwater_harvesting = st.selectbox("Rainwater Harvesting:", ["None", "Basic", "Comprehensive"])
    
    with col2:
        water_recycling = st.selectbox("Water Recycling:", ["None", "Greywater", "Full recycling"])
        irrigation_scheduling = st.selectbox("Irrigation Scheduling:", ["Manual", "Timer-based", "Soil moisture-based", "Weather-based"])
        drought_preparedness = st.slider("Drought Preparedness Level:", 1, 10, 5)
    
    with col3:
        groundwater_usage = st.selectbox("Groundwater Dependency:", ["High", "Moderate", "Low", "None"])
        water_quality_monitoring = st.selectbox("Water Quality Monitoring:", ["Never", "Annual", "Seasonal", "Monthly"])
        wetland_conservation = st.selectbox("Wetland/Water Body Conservation:", ["None", "Basic", "Active conservation"])
    
    # Input management
    st.markdown("### 🧪 Input Management")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### Fertilizer Practices")
        fertilizer_type = st.multiselect(
            "Fertilizer Types Used:",
            ["Synthetic NPK", "Organic compost", "Vermicompost", "Bio-fertilizers", "Rock minerals", "Liquid organic"]
        )
        
        nutrient_management = st.selectbox(
            "Nutrient Management:",
            ["Blanket application", "Soil test-based", "Precision agriculture", "4R principles"]
        )
        
        nitrogen_efficiency = st.slider("Nitrogen Use Efficiency (%):", 20, 80, 50)
    
    with col2:
        st.markdown("#### Pest & Disease Management")
        pest_management = st.selectbox(
            "Pest Management Approach:",
            ["Chemical-intensive", "Conventional", "Integrated Pest Management", "Organic methods", "Biological control"]
        )
        
        pesticide_reduction = st.slider("Pesticide Use Reduction (% from baseline):", 0, 100, 25)
        beneficial_insects = st.selectbox("Beneficial Insect Conservation:", ["None", "Basic", "Active promotion"])
    
    # Energy and carbon
    with st.expander("⚡ Energy & Carbon Management"):
        col1, col2 = st.columns(2)
        
        with col1:
            renewable_energy = st.slider("Renewable Energy Usage (%):", 0, 100, 10)
            fuel_efficiency = st.slider("Fuel Efficiency Measures:", 1, 10, 5)
            machinery_sharing = st.selectbox("Machinery Sharing:", ["None", "Occasional", "Regular", "Cooperative"])
        
        with col2:
            carbon_footprint = st.slider("Estimated Carbon Footprint (tons CO₂/ha/year):", 0.5, 10.0, 3.0, 0.1)
            carbon_offset = st.slider("Carbon Offset Activities (%):", 0, 100, 20)
            local_markets = st.slider("Local Market Sales (%):", 0, 100, 50)
    
    # Biodiversity and ecosystem
    with st.expander("🌿 Biodiversity & Ecosystem"):
        col1, col2 = st.columns(2)
        
        with col1:
            native_species = st.slider("Native Species Conservation (%):", 0, 100, 30)
            pollinator_support = st.selectbox("Pollinator Support:", ["None", "Basic", "Dedicated habitats", "Comprehensive"])
            agroforestry = st.slider("Agroforestry Practices (% of farm):", 0, 100, 10)
        
        with col2:
            wildlife_corridors = st.selectbox("Wildlife Corridors:", ["None", "Basic", "Well-developed"])
            seed_saving = st.selectbox("Seed Saving & Exchange:", ["None", "Personal use", "Community exchange"])
            genetic_diversity = st.slider("Crop Genetic Diversity Score:", 1, 10, 5)
    
    # Social and economic aspects
    with st.expander("👥 Social & Economic Sustainability"):
        col1, col2 = st.columns(2)
        
        with col1:
            fair_labor = st.selectbox("Fair Labor Practices:", ["Basic", "Good", "Excellent"])
            community_engagement = st.selectbox("Community Engagement:", ["Low", "Moderate", "High", "Very High"])
            knowledge_sharing = st.selectbox("Knowledge Sharing:", ["None", "Informal", "Formal programs"])
        
        with col2:
            economic_viability = st.slider("Economic Viability Score:", 1, 10, 6)
            value_addition = st.slider("Value Addition Activities (%):", 0, 100, 20)
            market_diversification = st.slider("Market Diversification:", 1, 10, 5)
    
    if st.button("🧮 Calculate Sustainability Score", type="primary"):
        with st.spinner("Calculating comprehensive sustainability score..."):
            sustainability_analysis = calculate_sustainability_score(
                farm_size, farming_type, crop_diversity, location, climate_zone, water_stress_level,
                soil_testing, organic_matter, erosion_control, tillage_practice, crop_rotation,
                cover_crops, composting, green_manure, soil_carbon, irrigation_type, water_efficiency,
                rainwater_harvesting, water_recycling, irrigation_scheduling, drought_preparedness,
                groundwater_usage, water_quality_monitoring, wetland_conservation, fertilizer_type,
                nutrient_management, nitrogen_efficiency, pest_management, pesticide_reduction,
                beneficial_insects, renewable_energy, fuel_efficiency, machinery_sharing,
                carbon_footprint, carbon_offset, local_markets, native_species, pollinator_support,
                agroforestry, wildlife_corridors, seed_saving, genetic_diversity, fair_labor,
                community_engagement, knowledge_sharing, economic_viability, value_addition,
                market_diversification
            )
            
            st.success("Sustainability assessment completed!")
            
            # Main sustainability score
            overall_score = sustainability_analysis['overall_score']
            
            # Score interpretation
            if overall_score >= 80:
                score_color = "green"
                rating = "Excellent"
                interpretation = "🌟 Outstanding sustainable farming practices!"
            elif overall_score >= 65:
                score_color = "lightgreen"
                rating = "Good"
                interpretation = "✅ Good sustainability practices with room for improvement"
            elif overall_score >= 50:
                score_color = "orange"
                rating = "Moderate"
                interpretation = "⚠️ Moderate sustainability - significant improvements needed"
            else:
                score_color = "red"
                rating = "Poor"
                interpretation = "🚨 Poor sustainability - urgent action required"
            
            # Display main score
            fig_score = go.Figure(go.Indicator(
                mode="gauge+number+delta",
                value=overall_score,
                domain={'x': [0, 1], 'y': [0, 1]},
                title={'text': "Overall Sustainability Score"},
                gauge={
                    'axis': {'range': [None, 100]},
                    'bar': {'color': score_color},
                    'steps': [
                        {'range': [0, 25], 'color': "red"},
                        {'range': [25, 50], 'color': "orange"},
                        {'range': [50, 75], 'color': "yellow"},
                        {'range': [75, 100], 'color': "green"}
                    ],
                    'threshold': {
                        'line': {'color': "black", 'width': 4},
                        'thickness': 0.75,
                        'value': 90
                    }
                }
            ))
            
            col1, col2 = st.columns([2, 1])
            
            with col1:
                st.plotly_chart(fig_score, use_container_width=True)
            
            with col2:
                st.markdown("### 📊 Score Breakdown")
                st.metric("Overall Score", f"{overall_score:.1f}/100", rating)
                st.info(interpretation)
                
                # Certification potential
                if overall_score >= 75:
                    st.success("🏆 Eligible for organic certification")
                elif overall_score >= 60:
                    st.warning("📋 Close to certification standards")
                else:
                    st.error("📝 Not ready for certification")
            
            # Category scores
            st.markdown("### 📈 Category-wise Analysis")
            
            categories = sustainability_analysis['category_scores']
            
            fig_categories = px.bar(
                x=list(categories.keys()),
                y=list(categories.values()),
                title="Sustainability Scores by Category",
                labels={'x': 'Category', 'y': 'Score'},
                color=list(categories.values()),
                color_continuous_scale="RdYlGn"
            )
            fig_categories.update_layout(xaxis_tickangle=-45)
            st.plotly_chart(fig_categories, use_container_width=True)
            
            # Strengths and weaknesses
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("### 💪 Strengths")
                for strength in sustainability_analysis['strengths']:
                    st.success(f"✅ {strength}")
            
            with col2:
                st.markdown("### 🎯 Areas for Improvement")
                for weakness in sustainability_analysis['weaknesses']:
                    st.warning(f"⚠️ {weakness}")
            
            # Improvement recommendations
            st.markdown("### 📋 Improvement Roadmap")
            
            recommendations = sustainability_analysis['recommendations']
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.markdown("#### 🚀 Quick Wins (0-6 months)")
                for rec in recommendations['short_term']:
                    st.write(f"• {rec}")
            
            with col2:
                st.markdown("#### 📈 Medium-term (6-18 months)")
                for rec in recommendations['medium_term']:
                    st.write(f"• {rec}")
            
            with col3:
                st.markdown("#### 🎯 Long-term (1-3 years)")
                for rec in recommendations['long_term']:
                    st.write(f"• {rec}")
            
            # Environmental impact
            st.markdown("### 🌍 Environmental Impact Assessment")
            
            impact_data = sustainability_analysis['environmental_impact']
            
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                carbon_status = "Negative" if impact_data['carbon_footprint'] < 0 else "Positive"
                st.metric(
                    "Carbon Footprint",
                    f"{impact_data['carbon_footprint']:.1f} tCO₂/ha/year",
                    carbon_status
                )
            
            with col2:
                st.metric(
                    "Water Efficiency",
                    f"{impact_data['water_efficiency']:.1f}%",
                    "Water saved"
                )
            
            with col3:
                st.metric(
                    "Biodiversity Score",
                    f"{impact_data['biodiversity_score']:.1f}/100",
                    "Species richness"
                )
            
            with col4:
                st.metric(
                    "Soil Health Index",
                    f"{impact_data['soil_health']:.1f}/100",
                    "Soil quality"
                )
            
            # Benchmarking
            st.markdown("### 📊 Benchmarking Against Standards")
            
            benchmark_data = sustainability_analysis['benchmarks']
            
            benchmark_df = pd.DataFrame([
                {"Standard": "Your Farm", "Score": overall_score},
                {"Standard": "Regional Average", "Score": benchmark_data['regional_avg']},
                {"Standard": "National Average", "Score": benchmark_data['national_avg']},
                {"Standard": "Organic Certification", "Score": benchmark_data['organic_standard']},
                {"Standard": "Best Practice", "Score": benchmark_data['best_practice']}
            ])
            
            fig_benchmark = px.bar(
                benchmark_df,
                x="Standard",
                y="Score",
                title="Sustainability Score Benchmarking",
                color="Score",
                color_continuous_scale="RdYlGn"
            )
            st.plotly_chart(fig_benchmark, use_container_width=True)
            
            # Certification readiness
            st.markdown("### 🏆 Certification Readiness")
            
            cert_data = sustainability_analysis['certification']
            
            for cert_type, details in cert_data.items():
                with st.expander(f"📜 {cert_type}"):
                    st.write(f"**Readiness:** {details['readiness']}%")
                    st.write(f"**Gap Analysis:** {details['gap_analysis']}")
                    st.write("**Required Actions:**")
                    for action in details['required_actions']:
                        st.write(f"• {action}")

def calculate_sustainability_score(farm_size, farming_type, crop_diversity, location, climate_zone, 
                                 water_stress_level, soil_testing, organic_matter, erosion_control,
                                 tillage_practice, crop_rotation, cover_crops, composting, green_manure,
                                 soil_carbon, irrigation_type, water_efficiency, rainwater_harvesting,
                                 water_recycling, irrigation_scheduling, drought_preparedness,
                                 groundwater_usage, water_quality_monitoring, wetland_conservation,
                                 fertilizer_type, nutrient_management, nitrogen_efficiency,
                                 pest_management, pesticide_reduction, beneficial_insects,
                                 renewable_energy, fuel_efficiency, machinery_sharing, carbon_footprint,
                                 carbon_offset, local_markets, native_species, pollinator_support,
                                 agroforestry, wildlife_corridors, seed_saving, genetic_diversity,
                                 fair_labor, community_engagement, knowledge_sharing, economic_viability,
                                 value_addition, market_diversification):
    """Calculate comprehensive sustainability score"""
    
    # Initialize category scores
    soil_score = calculate_soil_management_score(
        soil_testing, organic_matter, erosion_control, tillage_practice,
        crop_rotation, cover_crops, composting, green_manure, soil_carbon
    )
    
    water_score = calculate_water_management_score(
        irrigation_type, water_efficiency, rainwater_harvesting, water_recycling,
        irrigation_scheduling, drought_preparedness, groundwater_usage,
        water_quality_monitoring, wetland_conservation, water_stress_level
    )
    
    input_score = calculate_input_management_score(
        fertilizer_type, nutrient_management, nitrogen_efficiency,
        pest_management, pesticide_reduction, beneficial_insects
    )
    
    energy_score = calculate_energy_carbon_score(
        renewable_energy, fuel_efficiency, machinery_sharing,
        carbon_footprint, carbon_offset, local_markets
    )
    
    biodiversity_score = calculate_biodiversity_score(
        native_species, pollinator_support, agroforestry, wildlife_corridors,
        seed_saving, genetic_diversity, crop_diversity
    )
    
    social_score = calculate_social_economic_score(
        fair_labor, community_engagement, knowledge_sharing,
        economic_viability, value_addition, market_diversification
    )
    
    # Farming type bonus
    farming_bonus = get_farming_type_bonus(farming_type)
    
    # Calculate weighted overall score
    category_scores = {
        'Soil Management': soil_score,
        'Water Management': water_score,
        'Input Management': input_score,
        'Energy & Carbon': energy_score,
        'Biodiversity': biodiversity_score,
        'Social & Economic': social_score
    }
    
    # Weights for different categories
    weights = {
        'Soil Management': 0.20,
        'Water Management': 0.20,
        'Input Management': 0.20,
        'Energy & Carbon': 0.15,
        'Biodiversity': 0.15,
        'Social & Economic': 0.10
    }
    
    overall_score = sum(score * weights[category] for category, score in category_scores.items())
    overall_score += farming_bonus
    overall_score = min(100, max(0, overall_score))
    
    # Generate analysis
    strengths = identify_strengths(category_scores)
    weaknesses = identify_weaknesses(category_scores)
    recommendations = generate_recommendations(category_scores, farming_type)
    environmental_impact = calculate_environmental_impact(
        carbon_footprint, water_efficiency, biodiversity_score, soil_score
    )
    benchmarks = get_benchmarks(location, farming_type)
    certification = assess_certification_readiness(category_scores, farming_type)
    
    return {
        'overall_score': overall_score,
        'category_scores': category_scores,
        'strengths': strengths,
        'weaknesses': weaknesses,
        'recommendations': recommendations,
        'environmental_impact': environmental_impact,
        'benchmarks': benchmarks,
        'certification': certification
    }

def calculate_soil_management_score(soil_testing, organic_matter, erosion_control, tillage_practice,
                                  crop_rotation, cover_crops, composting, green_manure, soil_carbon):
    """Calculate soil management sustainability score"""
    
    score = 0
    
    # Soil testing
    testing_scores = {"Never": 0, "Rarely": 20, "Annually": 60, "Bi-annually": 80, "Seasonally": 100}
    score += testing_scores.get(soil_testing, 0) * 0.1
    
    # Organic matter
    if organic_matter >= 4:
        score += 15
    elif organic_matter >= 2.5:
        score += 10
    elif organic_matter >= 1.5:
        score += 5
    
    # Erosion control (bonus for each measure)
    score += len(erosion_control) * 3
    
    # Tillage practice
    tillage_scores = {"Conventional tillage": 0, "Reduced tillage": 5, "No-till": 15, "Strip-till": 10}
    score += tillage_scores.get(tillage_practice, 0)
    
    # Crop rotation
    rotation_scores = {"No rotation": 0, "2-year cycle": 5, "3-year cycle": 10, "4+ year cycle": 15}
    score += rotation_scores.get(crop_rotation, 0)
    
    # Cover crops
    cover_scores = {"Never": 0, "Occasionally": 5, "Regularly": 10, "Always": 15}
    score += cover_scores.get(cover_crops, 0)
    
    # Composting
    compost_scores = {"None": 0, "Small scale": 5, "Farm-wide": 10, "Commercial level": 15}
    score += compost_scores.get(composting, 0)
    
    # Green manure
    manure_scores = {"Never": 0, "Occasionally": 3, "Regularly": 7, "Extensively": 10}
    score += manure_scores.get(green_manure, 0)
    
    # Soil carbon
    score += min(soil_carbon * 5, 20)  # Max 20 points for carbon sequestration
    
    return min(100, score)

def calculate_water_management_score(irrigation_type, water_efficiency, rainwater_harvesting,
                                   water_recycling, irrigation_scheduling, drought_preparedness,
                                   groundwater_usage, water_quality_monitoring, wetland_conservation,
                                   water_stress_level):
    """Calculate water management sustainability score"""
    
    score = 0
    
    # Irrigation efficiency
    irrigation_scores = {
        "Flood irrigation": 5, "Furrow irrigation": 10, "Sprinkler": 15,
        "Drip irrigation": 25, "Micro-sprinkler": 20, "Rainwater dependent": 30
    }
    score += irrigation_scores.get(irrigation_type, 0)
    
    # Water use efficiency
    score += water_efficiency * 0.3  # Up to 30 points
    
    # Rainwater harvesting
    harvest_scores = {"None": 0, "Basic": 10, "Comprehensive": 20}
    score += harvest_scores.get(rainwater_harvesting, 0)
    
    # Water recycling
    recycle_scores = {"None": 0, "Greywater": 8, "Full recycling": 15}
    score += recycle_scores.get(water_recycling, 0)
    
    # Irrigation scheduling
    schedule_scores = {"Manual": 0, "Timer-based": 5, "Soil moisture-based": 12, "Weather-based": 15}
    score += schedule_scores.get(irrigation_scheduling, 0)
    
    # Drought preparedness (1-10 scale)
    score += drought_preparedness * 1.5
    
    # Groundwater usage (lower usage is better)
    gw_scores = {"High": 0, "Moderate": 5, "Low": 10, "None": 15}
    score += gw_scores.get(groundwater_usage, 0)
    
    # Water quality monitoring
    monitor_scores = {"Never": 0, "Annual": 3, "Seasonal": 6, "Monthly": 10}
    score += monitor_scores.get(water_quality_monitoring, 0)
    
    # Wetland conservation
    wetland_scores = {"None": 0, "Basic": 5, "Active conservation": 10}
    score += wetland_scores.get(wetland_conservation, 0)
    
    # Adjust for water stress level
    stress_multipliers = {"Low": 1.0, "Moderate": 1.1, "High": 1.2, "Severe": 1.3}
    score *= stress_multipliers.get(water_stress_level, 1.0)
    
    return min(100, score)

def calculate_input_management_score(fertilizer_type, nutrient_management, nitrogen_efficiency,
                                   pest_management, pesticide_reduction, beneficial_insects):
    """Calculate input management sustainability score"""
    
    score = 0
    
    # Fertilizer types (bonus for organic types)
    organic_fertilizers = ["Organic compost", "Vermicompost", "Bio-fertilizers", "Rock minerals", "Liquid organic"]
    organic_count = sum(1 for fert in fertilizer_type if fert in organic_fertilizers)
    synthetic_count = sum(1 for fert in fertilizer_type if fert == "Synthetic NPK")
    
    score += organic_count * 8  # Bonus for organic fertilizers
    score -= synthetic_count * 3  # Penalty for synthetic only
    
    # Nutrient management
    nutrient_scores = {
        "Blanket application": 0, "Soil test-based": 15,
        "Precision agriculture": 25, "4R principles": 20
    }
    score += nutrient_scores.get(nutrient_management, 0)
    
    # Nitrogen efficiency
    score += nitrogen_efficiency * 0.4  # Up to 32 points
    
    # Pest management
    pest_scores = {
        "Chemical-intensive": 0, "Conventional": 8, "Integrated Pest Management": 20,
        "Organic methods": 25, "Biological control": 30
    }
    score += pest_scores.get(pest_management, 0)
    
    # Pesticide reduction
    score += pesticide_reduction * 0.2  # Up to 20 points
    
    # Beneficial insects
    insect_scores = {"None": 0, "Basic": 5, "Active promotion": 15}
    score += insect_scores.get(beneficial_insects, 0)
    
    return min(100, score)

def calculate_energy_carbon_score(renewable_energy, fuel_efficiency, machinery_sharing,
                                carbon_footprint, carbon_offset, local_markets):
    """Calculate energy and carbon sustainability score"""
    
    score = 0
    
    # Renewable energy usage
    score += renewable_energy * 0.3  # Up to 30 points
    
    # Fuel efficiency (1-10 scale)
    score += fuel_efficiency * 3  # Up to 30 points
    
    # Machinery sharing
    sharing_scores = {"None": 0, "Occasional": 5, "Regular": 10, "Cooperative": 15}
    score += sharing_scores.get(machinery_sharing, 0)
    
    # Carbon footprint (lower is better)
    if carbon_footprint <= 2:
        score += 20
    elif carbon_footprint <= 4:
        score += 10
    elif carbon_footprint <= 6:
        score += 5
    # No points for high carbon footprint
    
    # Carbon offset activities
    score += carbon_offset * 0.15  # Up to 15 points
    
    # Local markets (shorter transport)
    score += local_markets * 0.1  # Up to 10 points
    
    return min(100, score)

def calculate_biodiversity_score(native_species, pollinator_support, agroforestry, wildlife_corridors,
                               seed_saving, genetic_diversity, crop_diversity):
    """Calculate biodiversity sustainability score"""
    
    score = 0
    
    # Native species conservation
    score += native_species * 0.15  # Up to 15 points
    
    # Pollinator support
    pollinator_scores = {"None": 0, "Basic": 8, "Dedicated habitats": 15, "Comprehensive": 20}
    score += pollinator_scores.get(pollinator_support, 0)
    
    # Agroforestry
    score += agroforestry * 0.2  # Up to 20 points
    
    # Wildlife corridors
    corridor_scores = {"None": 0, "Basic": 10, "Well-developed": 20}
    score += corridor_scores.get(wildlife_corridors, 0)
    
    # Seed saving
    seed_scores = {"None": 0, "Personal use": 8, "Community exchange": 15}
    score += seed_scores.get(seed_saving, 0)
    
    # Genetic diversity (1-10 scale)
    score += genetic_diversity * 2  # Up to 20 points
    
    # Crop diversity bonus
    if crop_diversity >= 10:
        score += 15
    elif crop_diversity >= 5:
        score += 10
    elif crop_diversity >= 3:
        score += 5
    
    return min(100, score)

def calculate_social_economic_score(fair_labor, community_engagement, knowledge_sharing,
                                  economic_viability, value_addition, market_diversification):
    """Calculate social and economic sustainability score"""
    
    score = 0
    
    # Fair labor practices
    labor_scores = {"Basic": 15, "Good": 25, "Excellent": 35}
    score += labor_scores.get(fair_labor, 0)
    
    # Community engagement
    community_scores = {"Low": 5, "Moderate": 15, "High": 25, "Very High": 35}
    score += community_scores.get(community_engagement, 0)
    
    # Knowledge sharing
    knowledge_scores = {"None": 0, "Informal": 10, "Formal programs": 20}
    score += knowledge_scores.get(knowledge_sharing, 0)
    
    # Economic viability (1-10 scale)
    score += economic_viability * 1.5  # Up to 15 points
    
    # Value addition
    score += value_addition * 0.1  # Up to 10 points
    
    # Market diversification (1-10 scale)
    score += market_diversification * 1.5  # Up to 15 points
    
    return min(100, score)

def get_farming_type_bonus(farming_type):
    """Get bonus points based on farming type"""
    
    bonuses = {
        "Conventional": 0,
        "Integrated": 5,
        "Organic": 10,
        "Biodynamic": 15,
        "Permaculture": 20
    }
    
    return bonuses.get(farming_type, 0)

def identify_strengths(category_scores):
    """Identify top performing categories as strengths"""
    
    strengths = []
    
    for category, score in category_scores.items():
        if score >= 80:
            strengths.append(f"Excellent {category.lower()} practices")
        elif score >= 65:
            strengths.append(f"Good {category.lower()} implementation")
    
    if not strengths:
        # Find the best performing category
        best_category = max(category_scores, key=category_scores.get)
        strengths.append(f"Relatively strong {best_category.lower()}")
    
    return strengths

def identify_weaknesses(category_scores):
    """Identify low performing categories as weaknesses"""
    
    weaknesses = []
    
    for category, score in category_scores.items():
        if score < 40:
            weaknesses.append(f"Poor {category.lower()} - needs immediate attention")
        elif score < 60:
            weaknesses.append(f"Moderate {category.lower()} - room for improvement")
    
    return weaknesses

def generate_recommendations(category_scores, farming_type):
    """Generate improvement recommendations based on scores"""
    
    short_term = []
    medium_term = []
    long_term = []
    
    # Soil management recommendations
    if category_scores['Soil Management'] < 60:
        short_term.append("Start soil testing and organic matter improvement")
        medium_term.append("Implement cover cropping and reduced tillage")
        long_term.append("Establish comprehensive soil health monitoring")
    
    # Water management recommendations
    if category_scores['Water Management'] < 60:
        short_term.append("Install efficient irrigation systems")
        medium_term.append("Implement rainwater harvesting")
        long_term.append("Develop integrated water management plan")
    
    # Input management recommendations
    if category_scores['Input Management'] < 60:
        short_term.append("Adopt soil test-based fertilizer application")
        medium_term.append("Transition to integrated pest management")
        long_term.append("Achieve 50% reduction in synthetic inputs")
    
    # Energy recommendations
    if category_scores['Energy & Carbon'] < 60:
        short_term.append("Improve fuel efficiency in farm operations")
        medium_term.append("Install renewable energy systems")
        long_term.append("Achieve carbon neutrality")
    
    # Biodiversity recommendations
    if category_scores['Biodiversity'] < 60:
        short_term.append("Plant pollinator-friendly crops")
        medium_term.append("Establish wildlife corridors")
        long_term.append("Implement comprehensive biodiversity conservation")
    
    # Social recommendations
    if category_scores['Social & Economic'] < 60:
        short_term.append("Improve labor conditions and community engagement")
        medium_term.append("Develop value-addition enterprises")
        long_term.append("Establish farmer producer organizations")
    
    # Add general recommendations
    if farming_type == "Conventional":
        medium_term.append("Consider transition to organic farming")
        long_term.append("Obtain organic certification")
    
    return {
        'short_term': short_term[:5],
        'medium_term': medium_term[:5],
        'long_term': long_term[:5]
    }

def calculate_environmental_impact(carbon_footprint, water_efficiency, biodiversity_score, soil_score):
    """Calculate environmental impact metrics"""
    
    # Carbon footprint (negative means carbon sequestration)
    carbon_impact = carbon_footprint - 3  # Baseline of 3 tons CO2/ha/year
    
    # Water efficiency impact
    water_impact = water_efficiency
    
    # Biodiversity impact
    biodiversity_impact = biodiversity_score
    
    # Soil health impact
    soil_impact = soil_score
    
    return {
        'carbon_footprint': carbon_impact,
        'water_efficiency': water_impact,
        'biodiversity_score': biodiversity_impact,
        'soil_health': soil_impact
    }

def get_benchmarks(location, farming_type):
    """Get benchmark scores for comparison"""
    
    # Regional variations
    regional_multipliers = {
        "North India": 1.0, "Central India": 0.9, "South India": 1.1,
        "East India": 0.95, "West India": 1.05, "Northeast India": 0.85
    }
    
    base_regional = 45 * regional_multipliers.get(location, 1.0)
    
    # National average
    national_avg = 50
    
    # Standards
    organic_standard = 75
    best_practice = 90
    
    return {
        'regional_avg': base_regional,
        'national_avg': national_avg,
        'organic_standard': organic_standard,
        'best_practice': best_practice
    }

def assess_certification_readiness(category_scores, farming_type):
    """Assess readiness for various certifications"""
    
    certifications = {}
    
    # Organic certification
    organic_readiness = min(category_scores['Soil Management'], category_scores['Input Management'])
    certifications['Organic Certification'] = {
        'readiness': organic_readiness,
        'gap_analysis': f"Need {75 - organic_readiness:.1f} more points" if organic_readiness < 75 else "Ready",
        'required_actions': get_organic_requirements(category_scores)
    }
    
    # Fair Trade certification
    fair_trade_readiness = min(category_scores['Social & Economic'], category_scores['Input Management'])
    certifications['Fair Trade Certification'] = {
        'readiness': fair_trade_readiness,
        'gap_analysis': f"Need {70 - fair_trade_readiness:.1f} more points" if fair_trade_readiness < 70 else "Ready",
        'required_actions': get_fair_trade_requirements(category_scores)
    }
    
    # Carbon certification
    carbon_readiness = min(category_scores['Energy & Carbon'], category_scores['Soil Management'])
    certifications['Carbon Certification'] = {
        'readiness': carbon_readiness,
        'gap_analysis': f"Need {65 - carbon_readiness:.1f} more points" if carbon_readiness < 65 else "Ready",
        'required_actions': get_carbon_requirements(category_scores)
    }
    
    return certifications

def get_organic_requirements(category_scores):
    """Get requirements for organic certification"""
    
    requirements = []
    
    if category_scores['Input Management'] < 75:
        requirements.append("Eliminate synthetic pesticides and fertilizers")
        requirements.append("Implement 3-year transition period")
    
    if category_scores['Soil Management'] < 75:
        requirements.append("Improve soil organic matter to >3%")
        requirements.append("Implement crop rotation system")
    
    requirements.append("Maintain detailed records")
    requirements.append("Annual third-party inspection")
    
    return requirements

def get_fair_trade_requirements(category_scores):
    """Get requirements for fair trade certification"""
    
    requirements = []
    
    if category_scores['Social & Economic'] < 70:
        requirements.append("Ensure fair wages for all workers")
        requirements.append("Provide safe working conditions")
        requirements.append("Establish democratic organization")
    
    requirements.append("Premium for community development")
    requirements.append("Environmental compliance")
    
    return requirements

def get_carbon_requirements(category_scores):
    """Get requirements for carbon certification"""
    
    requirements = []
    
    if category_scores['Energy & Carbon'] < 65:
        requirements.append("Reduce carbon footprint below 2 tons CO2/ha")
        requirements.append("Implement carbon sequestration practices")
    
    requirements.append("Annual carbon footprint assessment")
    requirements.append("Verification by accredited body")
    
    return requirements
