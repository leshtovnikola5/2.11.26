import streamlit as st

st.write(" Тест - Основи на компютърните системи ")

st.write("Какъв е външният източник, който подава данни на процесора?")
q1 = st.text_input("Отговор:", key="q1")

st.write("Съвременните процесори на каква честота работят?")
q2 = st.text_input("Отговор:", key="q2")

st.write("Колко може да са ядрата на съвременните процесори?")
q3 = st.text_input("Отговор:", key="q3")

st.write("Каква е най-често срещаната разрядност на процесора?")
q4 = st.text_input("Отговор:", key="q4")

st.write("Каква памет е кеш паметта?")
q5 = st.text_input("Отговор:", key="q5")

if st.button("Проверка"):
    tochki = 0

    if q1 == "памет":
        tochki += 1

    if q2 == "5Ghz":
        tochki += 1

    if q3 == "2, 4, 6, 8+":
        tochki += 1

    if q4 == "32/64 бита":
        tochki += 1

    if q5 == "високопроизводителна памет":
        tochki += 1

    st.write(f" Резултат е: {tochki} / 5")
