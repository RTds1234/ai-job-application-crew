# src/ui_style.py - gradient banner and agent cards

import streamlit as st

def show_banner():
    # unsafe_allow_html lets us use our own CSS/HTML (safe here: it's our text)
    st.markdown("""<style>
.hero {background: linear-gradient(135deg,#6366f1,#ec4899); padding: 2rem;
       border-radius: 16px; text-align: center; color: white;}
.hero h1 {color: white; margin: 0;}</style>
<div class="hero"><h1>🚀 AI Job Application Crew</h1>
<p>Four AI agents turn your resume into a winning application</p></div>
""", unsafe_allow_html=True)
    cards = ["📄 Resume Analyzer", "🔍 Job Analyst", "✍️ Writer", "🎤 Interview Coach"]
    for column, card in zip(st.columns(4), cards):
        column.info(card)  # one coloured card per agent
        