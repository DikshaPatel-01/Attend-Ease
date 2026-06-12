import streamlit as st
import base64
def header_home():

    
    logo_url = "images\Attend-EaseAppIcon.png"   
    with open(logo_url, "rb") as image_file:
        encoded = base64.b64encode(image_file.read()).decode()

    st.markdown(f"""
                    <div style="display:flex; justify-content:center;">
                        <img src="data:image/png;base64,{encoded}" width="160">
                    </div>
                    
                """,unsafe_allow_html=True,
                )
    st.markdown(f"""
                    <div style="display:flex; flex-direction:column; align-items:center; justify-content:center; margin-bottom:30px; margin-top:1px">
                        <h1 style='text-align:center; color:#0D1B2A'>Attend-Ease</h1>
                    </div>
                """,unsafe_allow_html=True)