
import streamlit as st

# Judul aplikasi
st.set_page_config(
    page_title="Konversi Suhu",
    page_icon="🌡️"
)

st.title("🌡️ Aplikasi Konversi Suhu")
st.write("Konversikan suhu dengan mudah!")

# Pilihan satuan
satuan = ["Celsius", "Fahrenheit", "Kelvin", "Reamur"]

col1, col2 = st.columns(2)

with col1:
    suhu = st.number_input(
        "Masukkan nilai suhu:",
        value=0.0
    )

with col2:
    dari = st.selectbox(
        "Dari satuan:",
        satuan
    )

ke = st.selectbox(
    "Konversi ke:",
    satuan
)

# Konversi ke Celsius terlebih dahulu
def ke_celsius(nilai, satuan):
    if satuan == "Celsius":
        return nilai
    elif satuan == "Fahrenheit":
        return (nilai - 32) * 5 / 9
    elif satuan == "Kelvin":
        return nilai - 273.15
    elif satuan == "Reamur":
        return nilai * 5 / 4

# Konversi dari Celsius ke satuan tujuan
def dari_celsius(nilai, satuan):
    if satuan == "Celsius":
        return nilai
    elif satuan == "Fahrenheit":
        return (nilai * 9 / 5) + 32
    elif satuan == "Kelvin":
        return nilai + 273.15
    elif satuan == "Reamur":
        return nilai * 4 / 5

# Tombol konversi
if st.button("Konversikan Sekarang"):
    celsius = ke_celsius(suhu, dari)
    hasil = dari_celsius(celsius, ke)

    if celsius < -273.15:
        st.error("Suhu tidak boleh di bawah nol mutlak!")
    else:
        st.success("Hasil Konversi:")
        st.subheader(
            f"{suhu}° {dari} = {hasil:.2f}° {ke}"
        )
      
