# %%

# Paket für Bearbeitung von Tabellen
import pandas as pd
import numpy as np

# Paket
## zuvor !pip install plotly
## ggf. auch !pip install nbformat
import plotly.express as px


def read_my_csv():
    # Einlesen eines Dataframes
    ## "\t" steht für das Trennzeichen in der txt-Datei (Tabulator anstelle von Beistrich)
    ## header = None: es gibt keine Überschriften in der txt-Datei
    df = pd.read_csv("data/ekg_data/01_Ruhe.txt", sep="\t", header=None)

    # Setzt die Columnnames im Dataframe
    df.columns = ["Messwerte in mV","Zeit in ms"]
    
    # Gibt den geladen Dataframe zurück
    return df

def read_activity_csv():
    df = pd.read_csv("data/activities/activity.csv")
    df["time_in_seconds"] = np.arange(len(df))
    df["time_in_minutes"] = df["time_in_seconds"] / 60  
    return df
    

def make_plot(df):

    # Erstellte einen Line Plot, der ersten 2000 Werte mit der Zeit aus der x-Achse
    fig = px.line(df.head(2000), x= "Zeit in ms", y="Messwerte in mV")
    return fig


def make_power_hr_plot(df):
    fig = px.line(df, x= "time_in_minutes", y=["PowerOriginal", "HeartRate"])

    # Farbig hinterlegte Herzfrequenzzonen
    fig.add_hrect(y0=0, y1=120,
                  fillcolor="lightblue",
                  opacity=0.15,
                  line_width=0,
                  annotation_text="Zone 1",
                  annotation_position="right")

    fig.add_hrect(y0=120, y1=140,
                  fillcolor="green",
                  opacity=0.15,
                  line_width=0,
                  annotation_text="Zone 2",
                  annotation_position="right")

    fig.add_hrect(y0=140, y1=160,
                  fillcolor="yellow",
                  opacity=0.15,
                  line_width=0,
                  annotation_text="Zone 3",
                  annotation_position="right")

    fig.add_hrect(y0=160, y1=180,
                  fillcolor="orange",
                  opacity=0.15,
                  line_width=0,
                  annotation_text="Zone 4",
                  annotation_position="right")

    fig.add_hrect(y0=180, y1=220,
                  fillcolor="red",
                  opacity=0.15,
                  line_width=0,
                  annotation_text="Zone 5",
                  annotation_position="right")

    # Trennlinien der Zonen
    fig.add_hline(y=120, line_dash="dash")
    fig.add_hline(y=140, line_dash="dash")
    fig.add_hline(y=160, line_dash="dash")
    fig.add_hline(y=180, line_dash="dash")

    return fig





if __name__ == "__main__":
    df_activity = read_activity_csv()
    #print(df_activity.head())
    pow_hr_figure = make_power_hr_plot(df_activity)
    pow_hr_figure.show()
# %%
