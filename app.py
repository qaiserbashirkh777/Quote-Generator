import streamlit as st
import random

st.set_page_config(page_title="Quote Generator", page_icon="💡")

st.title("💡 Simple Quote Generator")

# A small list of sample quotes
quotes = [
    "The best way to get started is to quit talking and begin doing. – Walt Disney",
    "Don't let yesterday take up too much of today. – Will Rogers",
    "It’s not whether you get knocked down, it’s whether you get up. – Vince Lombardi",
    "If you are working on something exciting, it will keep you motivated. – Steve Jobs",
    "Success is not in what you have, but who you are. – Bo Bennett",
    "Happiness is not something ready made. It comes from your own actions. – Dalai Lama",
]

if st.button("Generate Quote ✨"):
    quote = random.choice(quotes)
    st.success(quote)
