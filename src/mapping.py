# mapping.py

FEATURE_MAPPING = {
    "Soil Conditions": {
        "Soil Moisture (%)": {"col": "sensor_0", "type": "numeric"},
        "Soil Temperature (°C)": {"col": "sensor_1", "type": "numeric"},
        "pH Level": {"col": "sensor_2", "type": "numeric"},
        "Nitrogen Content (mg/kg)": {"col": "sensor_3", "type": "numeric"},
        "Phosphorus Content (mg/kg)": {"col": "sensor_4", "type": "numeric"},
        "Potassium Content (mg/kg)": {"col": "sensor_5", "type": "numeric"},
    },

    "Environmental Factors": {
        "Humidity (%)": {"col": "sensor_6", "type": "numeric"},
        "Rainfall (mm)": {"col": "sensor_7", "type": "numeric"},
        "Sunlight Hours": {"col": "sensor_8", "type": "numeric"},
        "Wind Speed (km/h)": {"col": "sensor_9", "type": "numeric"},
        "Air Temperature (°C)": {"col": "sensor_10", "type": "numeric"},
    },

    "Parcel Information": {
        "Soil Type": {
            "col": "parcel_0", "type": "categorical",
            "choices": ["Clay", "Loam", "Sand"]
        },
        "Crop Type": {
            "col": "parcel_1", "type": "categorical",
            "choices": ["Wheat", "Rice", "Corn", "Cotton", "Sugarcane"]
        },
        "Region / Plot ID": {
            "col": "parcel_2", "type": "categorical",
            "choices": ["North", "South", "East", "West"]
        }
    }
}
