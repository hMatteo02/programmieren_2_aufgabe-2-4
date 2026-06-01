import streamlit as st
import read_data # Ergänzen Ihr eigenes Modul
# Paket zum anzeigen der Bilder
from PIL import Image

# Eine Überschrift der ersten Ebene
st.write("# EKG APP")

# Eine Überschrift der zweiten Ebene
st.write("## Versuchsperson auswählen")


# Legen Sie eine neue Liste mit den Personennamen an indem Sie ihre 
# Funktionen aufrufen
person_dict = read_data.load_person_data()
person_names = read_data.get_person_list(person_dict)
# bzw: wenn Sie nicht zwei separate Funktionen haben
# person_names = read_data.get_person_list()


col1, col2 = st.columns(2)

with col1:
    st.session_state.current_user = st.selectbox(
        'Versuchsperson',
        options=person_names,
        key="sbVersuchsperson1"
    )

    st.write(f"Der Name der Person ist {st.session_state.current_user}")

    vorname, nachname = st.session_state.current_user.split(" ")
    picture_path = read_data.get_picture_path(vorname, nachname)

    
    st.write(f"Pfad des Bildes: {picture_path}")

with col2:
    vorname, nachname = st.session_state.current_user.split(" ")
    picture_path = read_data.get_picture_path(vorname, nachname)
    st.image(picture_path, caption=st.session_state.current_user)
    


        



   

