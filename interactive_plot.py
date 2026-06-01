import streamlit as st
import pandas as pd
from read_pandas import read_my_csv
from read_pandas import make_plot
from read_pandas import read_activity_csv
from read_pandas import make_power_hr_plot
 


# Wo startet sie Zeitreihe
# Wo endet sich
# Was ist die Maximale und Minimale Spannung
# Grafik
tab1, tab2 = st.tabs(["EKG-Data", "Power-Data"])

with tab1:
    st.header("EKG-Data")
    #st.write("# My Plot")

    df = read_my_csv()
    fig = make_plot(df)

    st.plotly_chart(fig)

with tab2:
    st.header("Power-Data")

    df = read_activity_csv()

    max_hr = df["HeartRate"].max()

    st.metric(
        label="Maximale Herzfrequenz",
        value=f"{max_hr:.0f} bpm"
    )

    fig = make_power_hr_plot(df)
    st.plotly_chart(fig)

    # --- Auswertung der Zonen ---
    zone_stats = pd.DataFrame({
        "Zone": ["Zone 1", "Zone 2", "Zone 3", "Zone 4", "Zone 5"],
        "HR_min": [0, 120, 140, 160, 180],
        "HR_max": [120, 140, 160, 180, 300]
    })

    results = []

    for _, row in zone_stats.iterrows():

        zone_df = df[
            (df["HeartRate"] >= row["HR_min"]) &
            (df["HeartRate"] < row["HR_max"])
        ]

        time_min = len(zone_df) / 60
        avg_power = zone_df["PowerOriginal"].mean()

        results.append({
            "Zone": row["Zone"],
            "Zeit [min]": round(time_min, 2),
            "Ø Leistung [W]": round(avg_power, 1)
        })

    results_df = pd.DataFrame(results)

    st.subheader("Zeit und Leistung pro Zone")
    st.dataframe(results_df)
    