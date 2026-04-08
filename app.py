import streamlit as st
from data import get_demand_data, get_supplier_data, get_logistics_data
from demand_model import forecast_demand
from supplier_model import score_suppliers
from inventory import calculate_eoq
from logistics import optimize_routes
from decision_model import train_decision_model, predict_order

st.title("🚀 Supply Chain AI Platform")

# Load data
demand_data = get_demand_data()
suppliers = get_supplier_data()
routes = get_logistics_data()

# Forecast
forecast = forecast_demand(demand_data)
st.subheader("📈 Demand Forecast")
st.write(forecast)

# Supplier ranking
ranked_suppliers = score_suppliers(suppliers)
st.subheader("🏭 Best Supplier")
st.write(ranked_suppliers)

# Inventory
eoq = calculate_eoq(2000)
st.subheader("📦 EOQ")
st.write(eoq)

# Logistics
route_opt = optimize_routes(routes)
st.subheader("🚚 Optimal Route")
st.write(route_opt)

# AI Decision
model = train_decision_model()

st.subheader("🧠 AI Strategy Generator")

demand_input = st.number_input("Forecast Demand", value=int(forecast[0]))
cost_input = st.number_input("Supplier Cost", value=10)
lead_input = st.number_input("Lead Time", value=5)
log_input = st.number_input("Logistics Cost", value=100)

if st.button("Generate Strategy"):
    order = predict_order(model, demand_input, cost_input, lead_input, log_input)
    st.success(f"Recommended Order Quantity: {order:.2f}")