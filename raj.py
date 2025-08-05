import streamlit as st
import pandas as pd
from datetime import datetime

# Sample data to simulate scraped opportunities
data = [
    {
        "Project Name": "Road Rehabilitation Project - Phase 2",
        "Client": "World Bank",
        "Country": "Kenya",
        "Sector": "Transport",
        "Summary": "EOI for consulting services in road design and supervision.",
        "Deadline": "2025-08-15",
        "Program": "Eastern Corridor Upgrade",
        "Budget (USD)": "5,000,000",
        "URL": "https://projects.worldbank.org/sample-project-1",
        "Compatibility Score": 92
    },
    {
        "Project Name": "Urban Traffic Management Study",
        "Client": "African Development Bank",
        "Country": "Nigeria",
        "Sector": "Traffic Studies",
        "Summary": "Consultancy for urban mobility assessment and planning.",
        "Deadline": "2025-08-12",
        "Program": "Urban Mobility Plan",
        "Budget (USD)": "1,200,000",
        "URL": "https://projects.afdb.org/sample-project-2",
        "Compatibility Score": 85
    },
]

df = pd.DataFrame(data)

# Title and filters
st.title("🌍 AI Agent - Daily EOI Monitoring Report")

st.sidebar.header("🔍 Filter Opportunities")
selected_country = st.sidebar.selectbox("Select Country", ["All"] + sorted(df["Country"].unique()))
score_threshold = st.sidebar.slider("Minimum Compatibility Score", 0, 100, 70)

# Apply filters
filtered_df = df[df["Compatibility Score"] >= score_threshold]
if selected_country != "All":
    filtered_df = filtered_df[filtered_df["Country"] == selected_country]

# Display filtered table
st.subheader("📋 Today's Opportunities")
st.dataframe(filtered_df.reset_index(drop=True))

# Chat-like interaction (simplified)
st.subheader("💬 Ask about an opportunity")
query = st.text_input("Type a keyword (e.g. 'Kenya', 'traffic', 'design'):")
if query:
    results = df[df.apply(lambda row: query.lower() in str(row).lower(), axis=1)]
    st.write(f"Found {len(results)} matching opportunities:")
    st.dataframe(results.reset_index(drop=True))

# Save filtered data to Excel
if st.button("📥 Download Filtered Report"):
    filename = f"daily_report_{datetime.now().strftime('%Y%m%d')}.xlsx"
    filtered_df.to_excel(filename, index=False)
    st.success(f"Report saved as {filename} (simulated).")
