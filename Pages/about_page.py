import streamlit as st

st.title("About Page")

def clean_text(text):
    text=text.replace('`','').replace("\n\n",'-->').replace('\n',' ').replace('-->','\n\n').strip()
    return text

expand=st.expander("About Streamlit")

text='''
    Streamlit is a Python framework used to build interactive web applications for data science and machine learning. It lets you create UI elements using pure Python without frontend technologies. This makes app development fast and simple.

Streamlit reruns the entire script whenever a user interacts with the app. To handle this, it provides session state to store values across reruns. Caching is used to improve performance by avoiding repeated computations.

Streamlit is mainly used for ML model demos, dashboards, and data visualization tools. It is ideal for rapid prototyping and internal applications. It is not designed for large-scale production web systems.

'''
with expand:
    expand.write(clean_text(text))