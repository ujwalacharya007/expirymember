import streamlit as st
import pandas as pd
from io import BytesIO

# Title in Nepali
st.title("सदस्यता समाप्ति विवरण खोज प्रणाली")

# -------------------------
# 1) CACHE THE DATA LOADING
# -------------------------
@st.cache_data
def load_data():
    df = pd.read_excel("xp.xlsx")
    df.columns = df.columns.str.strip().str.lower()
    df = df.rename(columns={
        "provice": "province",
        "municipality": "municipality"
    })
    return df

df = load_data()

# -------------------------
# 2) DROPDOWN SELECTION (NEPALI)
# -------------------------

# --- PROVINCE SELECTION ---
province_list = sorted(df["province"].dropna().unique())
province = st.selectbox("प्रदेश चयन गर्नुहोस्", province_list)

filtered_by_province = df[df["province"] == province]

# --- DISTRICT SELECTION ---
district_list = sorted(filtered_by_province["district"].dropna().unique())
district = st.selectbox("जिल्ला चयन गर्नुहोस्", district_list)

filtered_by_district = filtered_by_province[filtered_by_province["district"] == district]

# --- MUNICIPALITY SELECTION ---
mun_list = sorted(filtered_by_district["municipality"].dropna().unique())
municipality = st.selectbox("नगरपालिका/गाउँपालिका चयन गर्नुहोस्", mun_list)

filtered_by_mun = filtered_by_district[filtered_by_district["municipality"] == municipality]

# --- WARD SELECTION ---
ward_list = sorted(filtered_by_mun["ward"].dropna().unique())
ward = st.selectbox("वार्ड चयन गर्नुहोस्", ward_list)

# Final filtered data
final_data = filtered_by_mun[filtered_by_mun["ward"] == ward]

st.subheader("चयनित वार्डको विवरण")
st.dataframe(final_data)

# -------------------------
# 3) DOWNLOAD BUTTON (NEPALI)
# -------------------------
buffer = BytesIO()
final_data.to_excel(buffer, index=False, engine='openpyxl')
buffer.seek(0)

st.download_button(
    label="छानिएको डाटा Excel रूपमा डाउनलोड गर्नुहोस्",
    data=buffer,
    file_name=f"{province}_{district}_{municipality}_ward{ward}.xlsx",
    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
)
