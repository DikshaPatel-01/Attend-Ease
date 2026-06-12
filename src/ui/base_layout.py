import streamlit as st
from src.components.header import header_home
from src.ui.base_layout import style_base_dashboard , style_background_home , style_base_layout
from src.components.footer import footer_home

def home_screen():

    style_background_home()
    style_base_layout()
    header_home()

    col1 , col2 = st.columns(2)

    with col1:

        col11 , col12  = st.columns(2)
        with col11:
            st.image("images\Teacher mascot.png",width=120)
        with col12:
            st.header("I'm a Teacher")

        if st.button("Teacher Portal",width="stretch" , key="hs_tp",icon=':material/arrow_outward:' , icon_position="right"):
            st.session_state["login_state"] = "teacher"
            st.rerun()
    
    with col2:

        col11 , col12  = st.columns(2)
        with col11:
            st.image("images\student_mascot.png",width=120)
        with col12:
            st.header("I'm a Student")
        
        if st.button("Student Portal", width="stretch" ,key="hs_sp",icon=':material/arrow_outward:' , icon_position="right"):
            st.session_state["login_state"] = "student"
            st.rerun()

    footer_home()