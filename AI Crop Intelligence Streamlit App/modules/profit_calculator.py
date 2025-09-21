import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
import numpy as np

def show():
    st.header("🧮 Farmer Profit Calculator")
    st.markdown("Calculate expected profit: **Profit = (Yield × Price) - Total Costs**")
    
    # Crop and area information
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 🌾 Crop Details")
        crop_type = st.selectbox(
            "Select Crop:",
            ["Wheat", "Rice", "Corn", "Soybean", "Cotton", "Tomato", "Potato", "Onion", "Sugarcane"]
        )
        
        area_hectares = st.number_input(
            "Cultivation Area (hectares):",
            min_value=0.1, max_value=1000.0, value=2.0, step=0.1
        )
        
        expected_yield = st.number_input(
            "Expected Yield (tons/hectare):",
            min_value=0.1, max_value=100.0, value=5.0, step=0.1
        )
    
    with col2:
        st.markdown("### 💰 Market Information")
        selling_price = st.number_input(
            "Expected Selling Price (₹/kg):",
            min_value=1.0, max_value=500.0, value=25.0, step=0.5
        )
        
        market_location = st.selectbox(
            "Selling Market:",
            ["Local Market", "Mandi", "Direct to Consumer", "Processing Unit", "Export"]
        )
        
        selling_season = st.selectbox(
            "Selling Season:",
            ["Immediate Post-Harvest", "Peak Season", "Off-Season"]
        )
    
    # Cost breakdown
    st.markdown("### 💸 Cost Breakdown")
    
    # Pre-cultivation costs
    with st.expander("🚜 Pre-Cultivation Costs"):
        col1, col2 = st.columns(2)
        
        with col1:
            land_preparation = st.number_input(
                "Land Preparation (₹/hectare):", 
                min_value=0, max_value=50000, value=8000, step=500
            )
            
            seed_cost = st.number_input(
                "Seeds (₹/hectare):", 
                min_value=0, max_value=30000, value=5000, step=250
            )
        
        with col2:
            irrigation_setup = st.number_input(
                "Irrigation Setup (₹/hectare):", 
                min_value=0, max_value=25000, value=3000, step=500
            )
            
            soil_testing = st.number_input(
                "Soil Testing & Analysis (₹/hectare):", 
                min_value=0, max_value=5000, value=500, step=100
            )
    
    # Cultivation costs
    with st.expander("🌱 Cultivation Costs"):
        col1, col2 = st.columns(2)
        
        with col1:
            fertilizer_cost = st.number_input(
                "Fertilizers (₹/hectare):", 
                min_value=0, max_value=40000, value=12000, step=500
            )
            
            pesticide_cost = st.number_input(
                "Pesticides & Herbicides (₹/hectare):", 
                min_value=0, max_value=20000, value=6000, step=500
            )
            
            irrigation_cost = st.number_input(
                "Irrigation/Water (₹/hectare):", 
                min_value=0, max_value=15000, value=4000, step=250
            )
        
        with col2:
            labor_cost = st.number_input(
                "Labor (₹/hectare):", 
                min_value=0, max_value=50000, value=15000, step=1000
            )
            
            machinery_cost = st.number_input(
                "Machinery & Equipment (₹/hectare):", 
                min_value=0, max_value=25000, value=8000, step=500
            )
            
            monitoring_cost = st.number_input(
                "Monitoring & Maintenance (₹/hectare):", 
                min_value=0, max_value=10000, value=2000, step=250
            )
    
    # Post-harvest costs
    with st.expander("📦 Post-Harvest Costs"):
        col1, col2 = st.columns(2)
        
        with col1:
            harvesting_cost = st.number_input(
                "Harvesting (₹/hectare):", 
                min_value=0, max_value=20000, value=5000, step=500
            )
            
            processing_cost = st.number_input(
                "Processing/Cleaning (₹/hectare):", 
                min_value=0, max_value=15000, value=2000, step=250
            )
        
        with col2:
            storage_cost = st.number_input(
                "Storage (₹/hectare):", 
                min_value=0, max_value=10000, value=1500, step=250
            )
            
            transportation_cost = st.number_input(
                "Transportation to Market (₹/hectare):", 
                min_value=0, max_value=15000, value=3000, step=250
            )
    
    # Additional costs
    with st.expander("📋 Additional Costs"):
        col1, col2 = st.columns(2)
        
        with col1:
            insurance_cost = st.number_input(
                "Crop Insurance (₹/hectare):", 
                min_value=0, max_value=10000, value=1000, step=100
            )
            
            loan_interest = st.number_input(
                "Loan Interest (₹/hectare):", 
                min_value=0, max_value=15000, value=2000, step=250
            )
        
        with col2:
            miscellaneous_cost = st.number_input(
                "Miscellaneous Expenses (₹/hectare):", 
                min_value=0, max_value=10000, value=1500, step=250
            )
            
            market_fees = st.number_input(
                "Market Fees & Commission (₹/hectare):", 
                min_value=0, max_value=10000, value=2000, step=250
            )
    
    if st.button("💰 Calculate Profit", type="primary"):
        with st.spinner("Calculating profit analysis..."):
            profit_analysis = calculate_profit(
                crop_type, area_hectares, expected_yield, selling_price,
                market_location, selling_season,
                land_preparation, seed_cost, irrigation_setup, soil_testing,
                fertilizer_cost, pesticide_cost, irrigation_cost, labor_cost,
                machinery_cost, monitoring_cost, harvesting_cost, processing_cost,
                storage_cost, transportation_cost, insurance_cost, loan_interest,
                miscellaneous_cost, market_fees
            )
            
            st.success("Profit analysis completed!")
            
            # Main metrics
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric(
                    "Total Revenue",
                    f"₹{profit_analysis['total_revenue']:,.0f}",
                    f"₹{profit_analysis['revenue_per_hectare']:,.0f}/ha"
                )
            
            with col2:
                st.metric(
                    "Total Costs",
                    f"₹{profit_analysis['total_costs']:,.0f}",
                    f"₹{profit_analysis['cost_per_hectare']:,.0f}/ha"
                )
            
            with col3:
                profit_color = "normal" if profit_analysis['net_profit'] >= 0 else "inverse"
                st.metric(
                    "Net Profit",
                    f"₹{profit_analysis['net_profit']:,.0f}",
                    f"₹{profit_analysis['profit_per_hectare']:,.0f}/ha",
                    delta_color=profit_color
                )
            
            with col4:
                st.metric(
                    "Profit Margin",
                    f"{profit_analysis['profit_margin']:.1f}%",
                    f"ROI: {profit_analysis['roi']:.1f}%"
                )
            
            # Profitability assessment
            if profit_analysis['net_profit'] > 0:
                st.success(f"🟢 **Profitable Venture** - Expected profit of ₹{profit_analysis['net_profit']:,.0f}")
            else:
                st.error(f"🔴 **Loss Expected** - Projected loss of ₹{abs(profit_analysis['net_profit']):,.0f}")
            
            # Cost breakdown chart
            st.markdown("### 📊 Cost Breakdown Analysis")
            
            fig_costs = create_cost_breakdown_chart(profit_analysis['cost_breakdown'])
            st.plotly_chart(fig_costs, use_container_width=True)
            
            # Profit sensitivity analysis
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("### 📈 Price Sensitivity Analysis")
                
                price_sensitivity = analyze_price_sensitivity(
                    profit_analysis, selling_price, expected_yield, area_hectares
                )
                
                fig_price = create_sensitivity_chart(
                    price_sensitivity, "Price", "₹/kg"
                )
                st.plotly_chart(fig_price, use_container_width=True)
            
            with col2:
                st.markdown("### 🌾 Yield Sensitivity Analysis")
                
                yield_sensitivity = analyze_yield_sensitivity(
                    profit_analysis, selling_price, expected_yield, area_hectares
                )
                
                fig_yield = create_sensitivity_chart(
                    yield_sensitivity, "Yield", "tons/ha"
                )
                st.plotly_chart(fig_yield, use_container_width=True)
            
            # Break-even analysis
            st.markdown("### ⚖️ Break-even Analysis")
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                breakeven_yield = profit_analysis['total_costs'] / (selling_price * 1000 * area_hectares)
                st.metric(
                    "Break-even Yield",
                    f"{breakeven_yield:.2f} tons/ha",
                    f"{((expected_yield - breakeven_yield) / breakeven_yield * 100):+.1f}% margin"
                )
            
            with col2:
                breakeven_price = profit_analysis['total_costs'] / (expected_yield * 1000 * area_hectares)
                st.metric(
                    "Break-even Price",
                    f"₹{breakeven_price:.2f}/kg",
                    f"{((selling_price - breakeven_price) / breakeven_price * 100):+.1f}% margin"
                )
            
            with col3:
                breakeven_area = profit_analysis['total_costs'] / (expected_yield * selling_price * 1000)
                st.metric(
                    "Break-even Area",
                    f"{breakeven_area:.2f} hectares",
                    f"{((area_hectares - breakeven_area) / breakeven_area * 100):+.1f}% margin"
                )
            
            # Recommendations
            st.markdown("### 💡 Optimization Recommendations")
            
            recommendations = generate_profit_recommendations(profit_analysis, crop_type)
            
            for rec in recommendations:
                st.write(f"• {rec}")
            
            # Cost optimization opportunities
            st.markdown("### 🎯 Cost Optimization Opportunities")
            
            cost_items = profit_analysis['cost_breakdown']
            sorted_costs = sorted(cost_items.items(), key=lambda x: x[1], reverse=True)
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("**Highest Cost Items:**")
                for item, cost in sorted_costs[:5]:
                    percentage = (cost / profit_analysis['total_costs']) * 100
                    st.write(f"• {item}: ₹{cost:,.0f} ({percentage:.1f}%)")
            
            with col2:
                st.markdown("**Optimization Strategies:**")
                optimization_strategies = get_optimization_strategies(sorted_costs[:3])
                for strategy in optimization_strategies:
                    st.write(f"• {strategy}")

def calculate_profit(crop_type, area_hectares, expected_yield, selling_price,
                    market_location, selling_season, land_preparation, seed_cost,
                    irrigation_setup, soil_testing, fertilizer_cost, pesticide_cost,
                    irrigation_cost, labor_cost, machinery_cost, monitoring_cost,
                    harvesting_cost, processing_cost, storage_cost, transportation_cost,
                    insurance_cost, loan_interest, miscellaneous_cost, market_fees):
    """Calculate detailed profit analysis"""
    
    # Calculate total production
    total_yield_tons = expected_yield * area_hectares
    total_yield_kg = total_yield_tons * 1000
    
    # Calculate revenue
    gross_revenue = total_yield_kg * selling_price
    
    # Apply market location and season adjustments
    market_adjustments = {
        "Local Market": 0.95,
        "Mandi": 1.0,
        "Direct to Consumer": 1.15,
        "Processing Unit": 1.05,
        "Export": 1.25
    }
    
    season_adjustments = {
        "Immediate Post-Harvest": 0.90,
        "Peak Season": 1.0,
        "Off-Season": 1.20
    }
    
    revenue_multiplier = (
        market_adjustments.get(market_location, 1.0) *
        season_adjustments.get(selling_season, 1.0)
    )
    
    total_revenue = gross_revenue * revenue_multiplier
    
    # Calculate total costs per hectare
    cost_per_hectare = (
        land_preparation + seed_cost + irrigation_setup + soil_testing +
        fertilizer_cost + pesticide_cost + irrigation_cost + labor_cost +
        machinery_cost + monitoring_cost + harvesting_cost + processing_cost +
        storage_cost + transportation_cost + insurance_cost + loan_interest +
        miscellaneous_cost + market_fees
    )
    
    total_costs = cost_per_hectare * area_hectares
    
    # Calculate profit metrics
    net_profit = total_revenue - total_costs
    profit_per_hectare = net_profit / area_hectares
    revenue_per_hectare = total_revenue / area_hectares
    
    profit_margin = (net_profit / total_revenue) * 100 if total_revenue > 0 else 0
    roi = (net_profit / total_costs) * 100 if total_costs > 0 else 0
    
    # Cost breakdown
    cost_breakdown = {
        "Land Preparation": land_preparation * area_hectares,
        "Seeds": seed_cost * area_hectares,
        "Irrigation Setup": irrigation_setup * area_hectares,
        "Soil Testing": soil_testing * area_hectares,
        "Fertilizers": fertilizer_cost * area_hectares,
        "Pesticides": pesticide_cost * area_hectares,
        "Irrigation/Water": irrigation_cost * area_hectares,
        "Labor": labor_cost * area_hectares,
        "Machinery": machinery_cost * area_hectares,
        "Monitoring": monitoring_cost * area_hectares,
        "Harvesting": harvesting_cost * area_hectares,
        "Processing": processing_cost * area_hectares,
        "Storage": storage_cost * area_hectares,
        "Transportation": transportation_cost * area_hectares,
        "Insurance": insurance_cost * area_hectares,
        "Loan Interest": loan_interest * area_hectares,
        "Miscellaneous": miscellaneous_cost * area_hectares,
        "Market Fees": market_fees * area_hectares
    }
    
    return {
        "total_revenue": total_revenue,
        "total_costs": total_costs,
        "net_profit": net_profit,
        "profit_per_hectare": profit_per_hectare,
        "revenue_per_hectare": revenue_per_hectare,
        "cost_per_hectare": cost_per_hectare,
        "profit_margin": profit_margin,
        "roi": roi,
        "cost_breakdown": cost_breakdown,
        "total_yield_tons": total_yield_tons,
        "market_multiplier": revenue_multiplier
    }

def create_cost_breakdown_chart(cost_breakdown):
    """Create cost breakdown pie chart"""
    
    # Filter out zero costs and prepare data
    filtered_costs = {k: v for k, v in cost_breakdown.items() if v > 0}
    
    labels = list(filtered_costs.keys())
    values = list(filtered_costs.values())
    
    fig = go.Figure(data=[go.Pie(
        labels=labels,
        values=values,
        hole=0.3,
        textinfo='label+percent',
        textposition='auto'
    )])
    
    fig.update_layout(
        title="Cost Breakdown by Category",
        showlegend=True,
        height=500
    )
    
    return fig

def analyze_price_sensitivity(profit_analysis, base_price, expected_yield, area_hectares):
    """Analyze how profit changes with price variations"""
    
    price_range = np.linspace(base_price * 0.7, base_price * 1.3, 13)
    profits = []
    
    for price in price_range:
        revenue = expected_yield * area_hectares * 1000 * price * profit_analysis['market_multiplier']
        profit = revenue - profit_analysis['total_costs']
        profits.append(profit)
    
    return {"x_values": price_range, "y_values": profits}

def analyze_yield_sensitivity(profit_analysis, selling_price, base_yield, area_hectares):
    """Analyze how profit changes with yield variations"""
    
    yield_range = np.linspace(base_yield * 0.5, base_yield * 1.5, 13)
    profits = []
    
    for yield_val in yield_range:
        revenue = yield_val * area_hectares * 1000 * selling_price * profit_analysis['market_multiplier']
        profit = revenue - profit_analysis['total_costs']
        profits.append(profit)
    
    return {"x_values": yield_range, "y_values": profits}

def create_sensitivity_chart(sensitivity_data, x_label, x_unit):
    """Create sensitivity analysis chart"""
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=sensitivity_data["x_values"],
        y=sensitivity_data["y_values"],
        mode='lines+markers',
        name='Profit',
        line=dict(color='blue', width=3),
        marker=dict(size=6)
    ))
    
    # Add break-even line
    fig.add_hline(
        y=0,
        line_dash="dash",
        line_color="red",
        annotation_text="Break-even"
    )
    
    fig.update_layout(
        title=f"Profit Sensitivity to {x_label}",
        xaxis_title=f"{x_label} ({x_unit})",
        yaxis_title="Profit (₹)",
        hovermode='x unified'
    )
    
    return fig

def generate_profit_recommendations(profit_analysis, crop_type):
    """Generate recommendations to improve profitability"""
    
    recommendations = []
    
    if profit_analysis['net_profit'] < 0:
        recommendations.append("🔴 Current setup shows losses - consider cost reduction strategies")
        recommendations.append("📊 Review high-cost items and explore alternatives")
        recommendations.append("💰 Consider switching to higher-value crops or markets")
    elif profit_analysis['profit_margin'] < 15:
        recommendations.append("🟡 Low profit margins - optimize costs and pricing")
        recommendations.append("📈 Explore premium markets or value-added products")
    else:
        recommendations.append("🟢 Good profitability - maintain current practices")
        recommendations.append("📊 Consider scaling up operations")
    
    # ROI-based recommendations
    if profit_analysis['roi'] < 20:
        recommendations.append("⚠️ Low ROI - evaluate alternative investments")
    elif profit_analysis['roi'] > 50:
        recommendations.append("✅ Excellent ROI - consider expansion")
    
    # Cost-specific recommendations
    cost_breakdown = profit_analysis['cost_breakdown']
    total_costs = profit_analysis['total_costs']
    
    # Check if labor costs are too high
    if cost_breakdown.get('Labor', 0) / total_costs > 0.25:
        recommendations.append("🤖 Consider mechanization to reduce labor costs")
    
    # Check if fertilizer costs are too high
    if cost_breakdown.get('Fertilizers', 0) / total_costs > 0.20:
        recommendations.append("🧪 Optimize fertilizer usage through soil testing")
    
    # Check if transportation costs are high
    if cost_breakdown.get('Transportation', 0) / total_costs > 0.10:
        recommendations.append("🚛 Explore local markets to reduce transportation costs")
    
    return recommendations

def get_optimization_strategies(top_cost_items):
    """Get optimization strategies for top cost items"""
    
    strategies = []
    
    cost_optimization_map = {
        "Labor": "Consider mechanization or group labor arrangements",
        "Fertilizers": "Use soil testing for precise fertilizer application",
        "Pesticides": "Implement IPM to reduce chemical usage",
        "Machinery": "Share equipment with other farmers or use custom hiring",
        "Seeds": "Explore certified seed programs or seed production",
        "Transportation": "Develop farmer producer organizations for bulk transport",
        "Irrigation/Water": "Install drip irrigation for water efficiency",
        "Storage": "Use community storage facilities",
        "Harvesting": "Use mechanical harvesting for large areas",
        "Processing": "Add value through minimal processing"
    }
    
    for item_name, cost in top_cost_items:
        strategy = cost_optimization_map.get(item_name, "Review and optimize this cost category")
        strategies.append(strategy)
    
    return strategies
