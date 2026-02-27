import streamlit as st
import pandas as pd
from datetime import datetime
import os

# --- CONFIGURATION ---
# Change this path to the folder where you want to save your data
SAVE_FOLDER = "scrap_data_logs" 
if not os.path.exists(SAVE_FOLDER):
    os.makedirs(SAVE_FOLDER)

st.set_page_config(page_title="SCRAP", layout="wide")

# --- HEADER & CLOCK ---
col_title, col_clock = st.columns([3, 1])

with col_title:
    st.title("🏗️ SCRAP")
    st.subheader("Daily Work Inventory System")

with col_clock:
    # Digital Clock Display
    now = datetime.now()
    st.metric(label="Current Date & Time", value=now.strftime("%d %b, %H:%M:%S"))

# --- DATA PERSISTENCE ---
# Initialize session state to store the rows of the current day
if 'rows' not in st.session_state:
    st.session_state.rows = [{
        'Party Name': '', 'Location': '', 'Vehicle No': '', 
        'Revenue': 0.0, 'White Scrap (Qty)': 0.0, 'Green Scrap (Qty)': 0.0,
        'Party Rate': 0.0, 'Mill Rate': 0.0, 'Report': 0.0, 
        'Purchase': 0.0, 'Vehicle Charge': 0.0, 'GST': 0.0
    }]

def add_row():
    st.session_state.rows.append({
        'Party Name': '', 'Location': '', 'Vehicle No': '', 
        'Revenue': 0.0, 'White Scrap (Qty)': 0.0, 'Green Scrap (Qty)': 0.0,
        'Party Rate': 0.0, 'Mill Rate': 0.0, 'Report': 0.0, 
        'Purchase': 0.0, 'Vehicle Charge': 0.0, 'GST': 0.0
    })

# --- INPUT FORM ---
st.write("### Daily Entry Sheet")

data_to_display = []

for i, row in enumerate(st.session_state.rows):
    with st.expander(f"Vehicle Row #{i+1}", expanded=True):
        c1, c2, c3, c4 = st.columns(4)
        
        # User Inputs
        row['Party Name'] = c1.text_input("Party Name", value=row['Party Name'], key=f"party_{i}")
        row['Location'] = c2.text_input("Location", value=row['Location'], key=f"loc_{i}")
        row['Vehicle No'] = c3.text_input("Vehicle Number", value=row['Vehicle No'], key=f"veh_{i}")
        row['Revenue'] = c4.number_input("Revenue", value=row['Revenue'], key=f"rev_{i}")
        
        c5, c6, c7, c8 = st.columns(4)
        row['White Scrap (Qty)'] = c5.number_input("White Scrap Qty", value=row['White Scrap (Qty)'], key=f"white_{i}")
        row['Green Scrap (Qty)'] = c6.number_input("Green Scrap Qty", value=row['Green Scrap (Qty)'], key=f"green_{i}")
        row['Party Rate'] = c7.number_input("Party Rate", value=row['Party Rate'], key=f"prate_{i}")
        row['Mill Rate'] = c8.number_input("Mill Rate", value=row['Mill Rate'], key=f"mrate_{i}")
        
        c9, c10, c11, c12 = st.columns(4)
        row['Report'] = c9.number_input("Report Amount", value=row['Report'], key=f"rep_{i}")
        row['Purchase'] = c10.number_input("Purchase Amount", value=row['Purchase'], key=f"pur_{i}")
        row['Vehicle Charge'] = c11.number_input("Vehicle Charge", value=row['Vehicle Charge'], key=f"vchg_{i}")
        row['GST'] = c12.number_input("Total GST", value=row['GST'], key=f"gst_{i}")

        # AI Calculation: Total Saving = Purchase - Report - Vehicle Charge
        total_saving = row['Purchase'] - row['Report'] - row['Vehicle Charge']
        
        st.info(f"💡 **Calculated Saving for Vehicle {i+1}:** {total_saving}")
        row['Total Saving'] = total_saving

# --- BUTTONS ---
st.divider()
btn_col1, btn_col2 = st.columns(2)

with btn_col1:
    if st.button("➕ Add Next Vehicle", use_container_width=True):
        add_row()
        st.rerun()

with btn_col2:
    if st.button("💾 Save Info for Today", type="primary", use_container_width=True):
        df = pd.DataFrame(st.session_state.rows)
        # Add timestamp to filename to prevent overwriting
        filename = f"SCRAP_Log_{datetime.now().strftime('%Y-%m-%d_%H-%M')}.csv"
        filepath = os.path.join(SAVE_FOLDER, filename)
        
        df.to_csv(filepath, index=False)
        st.success(f"✅ Data saved successfully to: {filepath}")

# --- EDIT AUTHORITY ---
st.write("---")
st.subheader("📜 Summary Table (Preview)")
st.table(pd.DataFrame(st.session_state.rows))
