import streamlit as st
import pandas as pd
import numpy as np

#Background color 
st.markdown(
    """
    <style>
    .stApp {
        background-color: #e0f2fe;
    }

   
    </style>
    """,
    unsafe_allow_html=True
)
# Title of the app
st.title("Researcher Profile Page with STEM Data")

# Collect basic information
name = "Mr Dion Steven Tawanda Mazhawidza "
field = "Information Systems/ Data Analytics"
institution = "University of the Western Cape"
Hobbies = "Playing sports and reading books"
About = "I am a Mastercard Foundation Scholar pursuing a master’s degree in Information Systems, with hands-on experience through research projects and my role as an Information Systems Assistant. I specialise in data analytics, statistical analysis, and data visualization, translating complex datasets into actionable insights that support informed decision-making. Passionate about delivering data-driven solutions, I focus on extracting meaningful insights to help organizations achieve their goals. Committed to continuous learning and professional growth, I contribute to teams by turning raw data into clear, compelling stories that drive strategic business outcomes. I am actively seeking opportunities to apply my skills and practical experience while further developing my expertise in information systems, data analytics, and business intelligence."

# Display basic profile information
st.header("Researcher Overview")
st.write(f"**Name:** {name}")
st.write(f"**Field of Research:** {field}")
st.write(f"**Institution:** {institution}")
st.write(f"**Hobbies:** {Hobbies}")

st.header("About Me")
st.write(About)
 
st.image(
    "logistics-3125131_1280.jpg",
    caption="Data analytics (Picture)"
)
# Add a section for Education and Certificates. 
st.header("Education & Certifications")
st.write ("""
**Master of Information Systems (Data Analytics)** | Feb 2025 - Current  
University of the Western Cape  
- Research topic: Predicting Last-Mile Delivery Duration at a South African E-Retailer  
- Achievements: (2025) Mastercard Foundation Scholar  

**Post Graduate Diploma (Data Analytics and Business Intelligence)** | Feb 2023 - Jul 2024  
University of the Western Cape  
- Modules: Decision-Making in Business, Data Management, Statistics & Data Visualization, Data Analytics & Business Intelligence, Data Mining  
- Research topic: Predictive modelling for preoperative and intraoperative distal pancreatectomy surgery complications  
- Achievements: SS4LS Bursary (2023-2024), Golden Key International Honour Society  

**Bachelor of Commerce (Honours) in Information Systems** | Feb 2022 - Dec 2022  
University of the Western Cape  
- Majors: Information Systems  

**Bachelor of Commerce in Information Systems and Finance** | Feb 2019 – Dec 2021  
University of the Western Cape  
- Majors: Information Systems & Management  

**National Senior Certificate** | Jan 2013 – Dec 2017  
Prince Edward School  
- Subjects: Computing, Business Studies, Economics
""")
# Add a section for publications
st.header("Publications")
uploaded_file = st.file_uploader("Downloads", type = ["csv", "pdf"])

if uploaded_file:
    publications = pd.read_csv(uploaded_file)
    st.dataframe(publications)

    # Add filtering for year or keyword
    keyword = st.text_input("Filter by keyword", "")
    if keyword:
        filtered = publications[
            publications.apply(lambda row: keyword.lower() in row.astype(str).str.lower().values, axis=1)
        ]
        st.write(f"Filtered Results for '{keyword}':")
        st.dataframe(filtered)
    else:
        st.write("Showing all publications")

# Add a section for visualizing publication trends
st.header("Publication Trends")
if uploaded_file:
    if "Year" in publications.columns:
        year_counts = publications["Year"].value_counts().sort_index()
        st.bar_chart(year_counts)
    else:
        st.write("The CSV does not have a 'Year' column to visualize trends.")

# Add E-logitics Data Section
st.header("Explore STEM Data")

# Generate dummy data
physics_data = pd.DataFrame({
    "Experiment": ["Alpha Decay", "Beta Decay", "Gamma Ray Analysis", "Quark Study", "Higgs Boson"],
    "Energy (MeV)": [4.2, 1.5, 2.9, 3.4, 7.1],
    "Date": pd.date_range(start="2024-01-01", periods=5),
})


astronomy_data = pd.DataFrame({
    "Celestial Object": ["Mars", "Venus", "Jupiter", "Saturn", "Moon"],
    "Brightness (Magnitude)": [-2.0, -4.6, -1.8, 0.2, -12.7],
    "Observation Date": pd.date_range(start="2024-01-01", periods=5),
})

weather_data = pd.DataFrame({
    "City": ["Cape Town", "London", "New York", "Tokyo", "Sydney"],
    "Temperature (°C)": [25, 10, -3, 15, 30],
    "Humidity (%)": [65, 70, 55, 80, 50],
    "Recorded Date": pd.date_range(start="2024-01-01", periods=5),
})

engineering_data = pd.DataFrame({
    "Material": ["Steel", "Aluminium", "Copper", "Titanium", "Carbon Fiber"],
    "Tensile Strength (MPa)": [400, 310, 210, 950, 3500],
    "Density (g/cm³)": [7.85, 2.70, 8.96, 4.51, 1.60],
    "Test Date": pd.date_range(start="2024-01-01", periods=5),
})


# Tabbed view for Logistics data
st.subheader("Stem Data Viewer")
data_option = st.selectbox(
    "Choose a dataset to explore", 
    ["Physics Experiments", "Astronomy Observations", "Weather Data", "Engineering Data"]
)

if data_option == "Physics Experiments":
    st.write("### Physics Experiment Data")
    st.dataframe(physics_data)
    # Add widget to filter by Energy levels
    energy_filter = st.slider("Filter by Energy (MeV)", 0.0, 10.0, (0.0, 10.0))
    filtered_physics = physics_data[
        physics_data["Energy (MeV)"].between(energy_filter[0], energy_filter[1])
    ]
    st.write(f"Filtered Results for Energy Range {energy_filter}:")
    st.dataframe(filtered_physics)

elif data_option == "Astronomy Observations":
    st.write("### Astronomy Observation Data")
    st.dataframe(astronomy_data)
    # Add widget to filter by Brightness
    brightness_filter = st.slider("Filter by Brightness (Magnitude)", -15.0, 5.0, (-15.0, 5.0))
    filtered_astronomy = astronomy_data[
        astronomy_data["Brightness (Magnitude)"].between(brightness_filter[0], brightness_filter[1])
    ]
    st.write(f"Filtered Results for Brightness Range {brightness_filter}:")
    st.dataframe(filtered_astronomy)

elif data_option == "Weather Data":
    st.write("### Weather Data")
    st.dataframe(weather_data)
    # Add widgets to filter by temperature and humidity
    temp_filter = st.slider("Filter by Temperature (°C)", -10.0, 40.0, (-10.0, 40.0))
    humidity_filter = st.slider("Filter by Humidity (%)", 0, 100, (0, 100))
    filtered_weather = weather_data[
        weather_data["Temperature (°C)"].between(temp_filter[0], temp_filter[1]) &
        weather_data["Humidity (%)"].between(humidity_filter[0], humidity_filter[1])
    ]
    st.write(f"Filtered Results for Temperature {temp_filter} and Humidity {humidity_filter}:")
    st.dataframe(filtered_weather)

elif data_option == "Engineering Data":
    st.write("### Engineering Data")
    st.dataframe(engineering_data)
    # Add widgets to filter by temperature and humidity
    Strength_filter = st.slider("Filter by Tensile Strength ", 100, 4000, (100, 4000))
    Density_filter = st.slider("Filter by Density (g/cm³) ", 0, 10.0, (0, 10.0))
    filtered_engineering = engineering_data[
        engineering_data["Tensile Strength (MPa)"].between(Strength_filter[0], Strength_filter[1]) &
        engineering_data["Density (g/cm³)"].between(Density_filter[0], Density_filter[1])
    ]
    st.write(f"Filtered Results for Tensile Strength (MPa) {Strength_filter} and Density {Density_filter}:")
    st.dataframe(filtered_engineering)
    
    

# Add a contact section
st.header("Contact Information")
email = "diontawanda22@gmail.com"
st.write(f"You can reach {name} at {email}.")