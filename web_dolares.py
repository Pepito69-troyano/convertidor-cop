import streamlit as st
st.title("💱 Mi Primer Convertidor Web")
st.subheader("AQUI PODRAS CONVERTIR DE COP (PESOS COLOMBIANOS) A USD (DOLARES)")
name=st.text_input("Como de llamas?: ")
if name:
    st.write(f"Un gusto saludarte Señor(a) **{name}**!")
    dol=st.number_input("Cuantos pesos colombianos tienes?:", min_value=0.0, step=1000.0)
    tot=dol / 3689.29
    if st.button("Convertir a dolares"):
        st.success(f"Señor(a) **{name}** usted tiene **{round(tot,2)}** Dolares")

