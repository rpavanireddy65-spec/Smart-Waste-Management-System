import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="EcoTrack",
    page_icon="♻️",
    layout="wide"
)

st.title("♻️ EcoTrack")
st.subheader("Smart Waste Management System")

st.write(
    "Monitor garbage levels and manage waste collection efficiently."
)

bins = pd.DataFrame([
    ["BIN-101", "Main Street", "Dry Waste", 92],
    ["BIN-102", "School Road", "Wet Waste", 65],
    ["BIN-103", "Market Area", "Plastic Waste", 85],
    ["BIN-104", "Bus Stand", "Dry Waste", 40],
    ["BIN-105", "Park Street", "Wet Waste", 30],
    ["BIN-106", "Village Center", "Mixed Waste", 55]
], columns=[
    "Bin ID",
    "Area",
    "Waste Type",
    "Fill Level"
])

if "requests" not in st.session_state:
    st.session_state.requests = []

total = len(bins)

full = len(bins[bins["Fill Level"] >= 80])

capacity = 100 - bins["Fill Level"].mean()

col1, col2, col3 = st.columns(3)

col1.metric("Total Bins", total)

col2.metric("Available Capacity", f"{capacity:.0f}%")

col3.metric("Full Bins", full)

st.divider()

st.header("🗑️ Smart Bin Monitoring")

st.dataframe(bins, use_container_width=True)

st.header("📊 Waste Level Analysis")

st.bar_chart(
    bins.set_index("Bin ID")["Fill Level"]
)

st.header("⚠️ Garbage Collection Alerts")

for _, row in bins.iterrows():

    if row["Fill Level"] >= 80:

        st.error(
            f'{row["Bin ID"]} at {row["Area"]} '
            f'is {row["Fill Level"]}% full!'
        )

    else:

        st.success(
            f'{row["Bin ID"]} - Normal'
        )

st.divider()

st.header("🚛 Request Garbage Collection")

with st.form("pickup_form"):

    name = st.text_input("Your Name")

    area = st.text_input("Your Area")

    waste = st.selectbox(
        "Waste Type",
        ["Wet Waste", "Dry Waste", "Plastic Waste",
         "Mixed Waste", "E-Waste"]
    )

    submitted = st.form_submit_button("Submit Request")

    if submitted:

        if name.strip() and area.strip():

            st.session_state.requests.append({
                "Name": name,
                "Area": area,
                "Waste Type": waste
            })

            st.success("Pickup Request Submitted!")

        else:

            st.warning("Please enter your name and area.")

st.header("📋 Pickup Request History")

if st.session_state.requests:

    st.dataframe(
        pd.DataFrame(st.session_state.requests),
        use_container_width=True
    )

else:

    st.info("No pickup requests yet.")