import streamlit as st
import pydeck as pdk
import pandas as pd
import numpy as np
import requests
import os

def show():
    st.header("🗺️ Geo-location Integration")
    st.markdown("Show nearest mandi prices, weather, and soil statistics using location data")
    
    # Location input
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 📍 Location Selection")
        
        location_method = st.radio(
            "Choose location method:",
            ["Manual Entry", "GPS Coordinates", "Select from Map"]
        )
        
        if location_method == "Manual Entry":
            city = st.selectbox(
                "Select City:",
                ["Delhi", "Mumbai", "Bangalore", "Chennai", "Kolkata", "Hyderabad", 
                 "Pune", "Ahmedabad", "Jaipur", "Lucknow", "Kanpur", "Nagpur"]
            )
            state = st.selectbox(
                "Select State:",
                ["Delhi", "Maharashtra", "Karnataka", "Tamil Nadu", "West Bengal",
                 "Telangana", "Gujarat", "Rajasthan", "Uttar Pradesh", "Madhya Pradesh"]
            )
            
            coordinates = get_city_coordinates(city)
            
        elif location_method == "GPS Coordinates":
            latitude = st.number_input("Latitude:", min_value=-90.0, max_value=90.0, value=28.6139, step=0.0001, format="%.4f")
            longitude = st.number_input("Longitude:", min_value=-180.0, max_value=180.0, value=77.2090, step=0.0001, format="%.4f")
            coordinates = {"lat": latitude, "lon": longitude}
            city = "Custom Location"
            state = "Unknown"
        
        else:  # Select from Map
            st.info("Click on the map below to select location")
            coordinates = {"lat": 28.6139, "lon": 77.2090}  # Default to Delhi
            city = "Map Selected"
            state = "Unknown"
    
    with col2:
        st.markdown("### 🎯 Search Radius")
        search_radius = st.slider("Search Radius (km):", 10, 200, 50)
        
        data_sources = st.multiselect(
            "Data Sources to Include:",
            ["Mandi Prices", "Weather Stations", "Soil Testing Centers", "Agricultural Markets", "Storage Facilities"],
            default=["Mandi Prices", "Weather Stations"]
        )
        
        update_frequency = st.selectbox(
            "Update Frequency:",
            ["Real-time", "Hourly", "Daily", "Weekly"]
        )
    
    # Map display
    if coordinates:
        st.markdown("### 🗺️ Location Map")
        
        # Create map data
        map_data = create_map_data(coordinates, search_radius, data_sources)
        
        # Create pydeck map
        view_state = pdk.ViewState(
            latitude=coordinates["lat"],
            longitude=coordinates["lon"],
            zoom=10,
            pitch=0
        )
        
        # Main location layer
        main_point_layer = pdk.Layer(
            "ScatterplotLayer",
            data=[{"lat": coordinates["lat"], "lon": coordinates["lon"], "size": 200}],
            get_position=["lon", "lat"],
            get_color=[255, 0, 0, 160],
            get_radius="size",
            radius_scale=10,
        )
        
        # Nearby facilities layers
        layers = [main_point_layer]
        
        if map_data['mandis']:
            mandi_layer = pdk.Layer(
                "ScatterplotLayer",
                data=map_data['mandis'],
                get_position=["lon", "lat"],
                get_color=[0, 255, 0, 160],
                get_radius=100,
                radius_scale=10,
            )
            layers.append(mandi_layer)
        
        if map_data['weather_stations']:
            weather_layer = pdk.Layer(
                "ScatterplotLayer",
                data=map_data['weather_stations'],
                get_position=["lon", "lat"],
                get_color=[0, 0, 255, 160],
                get_radius=80,
                radius_scale=10,
            )
            layers.append(weather_layer)
        
        # Search radius circle
        circle_layer = pdk.Layer(
            "ScatterplotLayer",
            data=[{"lat": coordinates["lat"], "lon": coordinates["lon"], "radius": search_radius * 1000}],
            get_position=["lon", "lat"],
            get_color=[100, 100, 100, 50],
            get_radius="radius",
            radius_scale=1,
            stroked=True,
            get_line_color=[100, 100, 100, 100],
            line_width_min_pixels=2,
            filled=False
        )
        layers.append(circle_layer)
        
        # Create deck
        deck = pdk.Deck(
            map_style="mapbox://styles/mapbox/light-v9",
            initial_view_state=view_state,
            layers=layers,
            tooltip={
                "text": "Location: {name}\nType: {type}\nDistance: {distance} km"
            }
        )
        
        st.pydeck_chart(deck)
        
        # Legend
        col1, col2, col3 = st.columns(3)
        with col1:
            st.markdown("🔴 **Your Location**")
        with col2:
            st.markdown("🟢 **Mandi/Markets**")
        with col3:
            st.markdown("🔵 **Weather Stations**")
    
    if st.button("🔍 Find Nearby Services", type="primary"):
        with st.spinner("Searching for nearby agricultural services..."):
            results = find_nearby_services(coordinates, search_radius, data_sources)
            
            st.success(f"Found {len(results['all_results'])} nearby services!")
            
            # Display results by category
            if "Mandi Prices" in data_sources and results['mandis']:
                st.markdown("### 🏪 Nearest Mandi Prices")
                
                mandi_df = pd.DataFrame(results['mandis'])
                
                # Display as cards
                for _, mandi in mandi_df.iterrows():
                    with st.expander(f"📍 {mandi['name']} - {mandi['distance']:.1f} km"):
                        col1, col2 = st.columns(2)
                        
                        with col1:
                            st.write(f"**Address:** {mandi['address']}")
                            st.write(f"**Contact:** {mandi['contact']}")
                            st.write(f"**Operating Hours:** {mandi['hours']}")
                        
                        with col2:
                            st.markdown("**Current Prices:**")
                            for commodity, price in mandi['prices'].items():
                                st.write(f"• {commodity}: ₹{price}/quintal")
            
            if "Weather Stations" in data_sources and results['weather']:
                st.markdown("### 🌤️ Weather Information")
                
                weather_data = results['weather'][0]  # Closest weather station
                
                col1, col2, col3, col4 = st.columns(4)
                
                with col1:
                    st.metric("Temperature", f"{weather_data['temperature']}°C")
                with col2:
                    st.metric("Humidity", f"{weather_data['humidity']}%")
                with col3:
                    st.metric("Rainfall", f"{weather_data['rainfall']} mm")
                with col4:
                    st.metric("Wind Speed", f"{weather_data['wind_speed']} km/h")
                
                # Weather forecast
                st.markdown("#### 📅 5-Day Forecast")
                forecast_df = pd.DataFrame(weather_data['forecast'])
                st.dataframe(forecast_df, use_container_width=True)
            
            if "Soil Testing Centers" in data_sources and results['soil_centers']:
                st.markdown("### 🧪 Soil Testing Centers")
                
                for center in results['soil_centers']:
                    with st.expander(f"🏢 {center['name']} - {center['distance']:.1f} km"):
                        col1, col2 = st.columns(2)
                        
                        with col1:
                            st.write(f"**Address:** {center['address']}")
                            st.write(f"**Contact:** {center['contact']}")
                            st.write(f"**Services:** {', '.join(center['services'])}")
                        
                        with col2:
                            st.write(f"**Cost:** ₹{center['cost']}")
                            st.write(f"**Turnaround Time:** {center['turnaround']}")
                            st.write(f"**Rating:** {center['rating']}/5")
            
            if "Agricultural Markets" in data_sources and results['markets']:
                st.markdown("### 🛒 Agricultural Markets")
                
                for market in results['markets']:
                    with st.expander(f"🏬 {market['name']} - {market['distance']:.1f} km"):
                        col1, col2 = st.columns(2)
                        
                        with col1:
                            st.write(f"**Type:** {market['type']}")
                            st.write(f"**Specialization:** {market['specialization']}")
                            st.write(f"**Contact:** {market['contact']}")
                        
                        with col2:
                            st.markdown("**Available Services:**")
                            for service in market['services']:
                                st.write(f"• {service}")
            
            if "Storage Facilities" in data_sources and results['storage']:
                st.markdown("### 🏪 Storage Facilities")
                
                for facility in results['storage']:
                    with st.expander(f"🏗️ {facility['name']} - {facility['distance']:.1f} km"):
                        col1, col2 = st.columns(2)
                        
                        with col1:
                            st.write(f"**Type:** {facility['type']}")
                            st.write(f"**Capacity:** {facility['capacity']} MT")
                            st.write(f"**Contact:** {facility['contact']}")
                        
                        with col2:
                            st.write(f"**Rate:** ₹{facility['rate']}/MT/month")
                            st.write(f"**Availability:** {facility['availability']}")
                            st.write(f"**Facilities:** {', '.join(facility['facilities'])}")
    
    # Additional services
    st.markdown("### 🚀 Additional Services")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("📱 Get Mobile Alerts"):
            st.success("Mobile alerts enabled for this location!")
            st.info("You'll receive notifications about price changes, weather updates, and market information.")
    
    with col2:
        if st.button("📊 Historical Data"):
            historical_data = get_historical_data(coordinates)
            
            st.markdown("#### 📈 Price Trends (Last 30 days)")
            price_chart_data = pd.DataFrame(historical_data['prices'])
            st.line_chart(price_chart_data.set_index('date'))
            
            st.markdown("#### 🌧️ Weather Patterns")
            weather_chart_data = pd.DataFrame(historical_data['weather'])
            st.line_chart(weather_chart_data.set_index('date')[['temperature', 'rainfall']])
    
    with col3:
        if st.button("🔄 Compare Locations"):
            comparison_data = compare_nearby_locations(coordinates, search_radius)
            
            st.markdown("#### 📊 Location Comparison")
            comparison_df = pd.DataFrame(comparison_data)
            st.dataframe(comparison_df, use_container_width=True)

def get_city_coordinates(city):
    """Get coordinates for a city"""
    
    city_coords = {
        "Delhi": {"lat": 28.6139, "lon": 77.2090},
        "Mumbai": {"lat": 19.0760, "lon": 72.8777},
        "Bangalore": {"lat": 12.9716, "lon": 77.5946},
        "Chennai": {"lat": 13.0827, "lon": 80.2707},
        "Kolkata": {"lat": 22.5726, "lon": 88.3639},
        "Hyderabad": {"lat": 17.3850, "lon": 78.4867},
        "Pune": {"lat": 18.5204, "lon": 73.8567},
        "Ahmedabad": {"lat": 23.0225, "lon": 72.5714},
        "Jaipur": {"lat": 26.9124, "lon": 75.7873},
        "Lucknow": {"lat": 26.8467, "lon": 80.9462},
        "Kanpur": {"lat": 26.4499, "lon": 80.3319},
        "Nagpur": {"lat": 21.1458, "lon": 79.0882}
    }
    
    return city_coords.get(city, {"lat": 28.6139, "lon": 77.2090})

def create_map_data(coordinates, radius, data_sources):
    """Create data for map visualization"""
    
    map_data = {
        'mandis': [],
        'weather_stations': [],
        'soil_centers': [],
        'markets': [],
        'storage': []
    }
    
    # Generate sample nearby locations
    np.random.seed(42)
    
    if "Mandi Prices" in data_sources:
        for i in range(5):
            # Generate random coordinates within radius
            angle = np.random.uniform(0, 2 * np.pi)
            distance = np.random.uniform(5, radius)
            
            lat_offset = (distance / 111) * np.cos(angle)  # Rough conversion
            lon_offset = (distance / (111 * np.cos(np.radians(coordinates["lat"])))) * np.sin(angle)
            
            map_data['mandis'].append({
                "lat": coordinates["lat"] + lat_offset,
                "lon": coordinates["lon"] + lon_offset,
                "name": f"Mandi {i+1}",
                "type": "Mandi",
                "distance": distance
            })
    
    if "Weather Stations" in data_sources:
        for i in range(3):
            angle = np.random.uniform(0, 2 * np.pi)
            distance = np.random.uniform(10, radius)
            
            lat_offset = (distance / 111) * np.cos(angle)
            lon_offset = (distance / (111 * np.cos(np.radians(coordinates["lat"])))) * np.sin(angle)
            
            map_data['weather_stations'].append({
                "lat": coordinates["lat"] + lat_offset,
                "lon": coordinates["lon"] + lon_offset,
                "name": f"Weather Station {i+1}",
                "type": "Weather",
                "distance": distance
            })
    
    return map_data

def find_nearby_services(coordinates, radius, data_sources):
    """Find nearby agricultural services"""
    
    results = {
        'mandis': [],
        'weather': [],
        'soil_centers': [],
        'markets': [],
        'storage': [],
        'all_results': []
    }
    
    # Generate sample mandi data
    if "Mandi Prices" in data_sources:
        mandis = [
            {
                "name": "Central Mandi",
                "distance": 12.5,
                "address": "Main Market Road, Sector 15",
                "contact": "+91-9876543210",
                "hours": "6:00 AM - 6:00 PM",
                "prices": {
                    "Wheat": 2450,
                    "Rice": 3200,
                    "Corn": 1800,
                    "Soybean": 4200
                }
            },
            {
                "name": "Agricultural Market Yard",
                "distance": 18.3,
                "address": "Highway Junction, Near Bus Stand",
                "contact": "+91-9876543211",
                "hours": "5:00 AM - 7:00 PM",
                "prices": {
                    "Wheat": 2470,
                    "Rice": 3180,
                    "Corn": 1820,
                    "Cotton": 6500
                }
            },
            {
                "name": "Farmers Market",
                "distance": 25.7,
                "address": "Village Square, Main Street",
                "contact": "+91-9876543212",
                "hours": "7:00 AM - 5:00 PM",
                "prices": {
                    "Vegetables": 850,
                    "Fruits": 1200,
                    "Pulses": 7500
                }
            }
        ]
        results['mandis'] = mandis
        results['all_results'].extend(mandis)
    
    # Generate sample weather data
    if "Weather Stations" in data_sources:
        weather_data = {
            "station": "Regional Weather Center",
            "distance": 8.2,
            "temperature": 28,
            "humidity": 65,
            "rainfall": 12,
            "wind_speed": 15,
            "forecast": [
                {"date": "Today", "temp_min": 22, "temp_max": 32, "humidity": 65, "rainfall": 0},
                {"date": "Tomorrow", "temp_min": 24, "temp_max": 34, "humidity": 70, "rainfall": 5},
                {"date": "Day 3", "temp_min": 23, "temp_max": 31, "humidity": 75, "rainfall": 15},
                {"date": "Day 4", "temp_min": 21, "temp_max": 29, "humidity": 80, "rainfall": 25},
                {"date": "Day 5", "temp_min": 20, "temp_max": 28, "humidity": 78, "rainfall": 10}
            ]
        }
        results['weather'] = [weather_data]
        results['all_results'].append(weather_data)
    
    # Generate sample soil testing centers
    if "Soil Testing Centers" in data_sources:
        soil_centers = [
            {
                "name": "Agricultural Soil Lab",
                "distance": 15.4,
                "address": "University Campus, Research Block",
                "contact": "+91-9876543213",
                "services": ["pH Testing", "NPK Analysis", "Micronutrient Test", "Heavy Metal Analysis"],
                "cost": 500,
                "turnaround": "3-5 days",
                "rating": 4.5
            },
            {
                "name": "Krishi Vigyan Kendra",
                "distance": 22.1,
                "address": "Block Headquarters, Extension Center",
                "contact": "+91-9876543214",
                "services": ["Basic Soil Test", "Fertility Assessment", "Organic Matter"],
                "cost": 300,
                "turnaround": "7-10 days",
                "rating": 4.2
            }
        ]
        results['soil_centers'] = soil_centers
        results['all_results'].extend(soil_centers)
    
    # Generate sample agricultural markets
    if "Agricultural Markets" in data_sources:
        markets = [
            {
                "name": "Regional Agricultural Market",
                "distance": 19.6,
                "type": "Wholesale Market",
                "specialization": "Grains & Pulses",
                "contact": "+91-9876543215",
                "services": ["Bulk Trading", "Storage", "Transportation", "Quality Testing"]
            },
            {
                "name": "Organic Produce Market",
                "distance": 28.3,
                "type": "Specialty Market",
                "specialization": "Organic Products",
                "contact": "+91-9876543216",
                "services": ["Certification", "Premium Pricing", "Export Facilitation"]
            }
        ]
        results['markets'] = markets
        results['all_results'].extend(markets)
    
    # Generate sample storage facilities
    if "Storage Facilities" in data_sources:
        storage_facilities = [
            {
                "name": "Modern Storage Complex",
                "distance": 14.8,
                "type": "Warehouse",
                "capacity": 1000,
                "contact": "+91-9876543217",
                "rate": 50,
                "availability": "80% Available",
                "facilities": ["Climate Control", "Pest Control", "Security", "Loading Dock"]
            },
            {
                "name": "Cold Storage Unit",
                "distance": 31.2,
                "type": "Cold Storage",
                "capacity": 500,
                "contact": "+91-9876543218",
                "rate": 120,
                "availability": "60% Available",
                "facilities": ["Temperature Control", "Humidity Control", "Rapid Freezing"]
            }
        ]
        results['storage'] = storage_facilities
        results['all_results'].extend(storage_facilities)
    
    return results

def get_historical_data(coordinates):
    """Get historical price and weather data for location"""
    
    # Generate sample historical data
    dates = pd.date_range(end='today', periods=30, freq='D')
    
    # Price trends
    np.random.seed(42)
    wheat_base = 2450
    rice_base = 3200
    
    price_data = []
    for i, date in enumerate(dates):
        wheat_price = wheat_base + np.random.normal(0, 50) + (i * 2)  # Slight upward trend
        rice_price = rice_base + np.random.normal(0, 80) + (i * 1.5)
        
        price_data.append({
            "date": date.strftime("%Y-%m-%d"),
            "wheat": wheat_price,
            "rice": rice_price
        })
    
    # Weather patterns
    weather_data = []
    for i, date in enumerate(dates):
        temp = 25 + np.random.normal(0, 3) + 2 * np.sin(i * 0.2)  # Seasonal variation
        rainfall = max(0, np.random.exponential(5))  # Occasional rainfall
        
        weather_data.append({
            "date": date.strftime("%Y-%m-%d"),
            "temperature": temp,
            "rainfall": rainfall
        })
    
    return {
        "prices": price_data,
        "weather": weather_data
    }

def compare_nearby_locations(coordinates, radius):
    """Compare agricultural metrics across nearby locations"""
    
    locations = [
        {
            "Location": "Current Location",
            "Avg_Wheat_Price": 2450,
            "Avg_Rice_Price": 3200,
            "Storage_Availability": "Good",
            "Weather_Rating": 4.2,
            "Market_Access": "Excellent"
        },
        {
            "Location": "15 km North",
            "Avg_Wheat_Price": 2480,
            "Avg_Rice_Price": 3150,
            "Storage_Availability": "Limited",
            "Weather_Rating": 4.0,
            "Market_Access": "Good"
        },
        {
            "Location": "25 km East",
            "Avg_Wheat_Price": 2420,
            "Avg_Rice_Price": 3250,
            "Storage_Availability": "Excellent",
            "Weather_Rating": 4.5,
            "Market_Access": "Good"
        },
        {
            "Location": "30 km South",
            "Avg_Wheat_Price": 2500,
            "Avg_Rice_Price": 3100,
            "Storage_Availability": "Good",
            "Weather_Rating": 3.8,
            "Market_Access": "Fair"
        }
    ]
    
    return locations
