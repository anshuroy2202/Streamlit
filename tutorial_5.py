#                           session state
# whenever we make anykind of changes in the streamlit it reruns the whole script which is not good 
# so the data is lost whenever the streamlit is reruned so to store them we use session state just like the session storage in the javascript

import streamlit as st

st.title("Session State")
st.header("Without Session State")
counter=0

st.write(counter)

#  you can see the problem like the react where they are nt changing the values 
if st.button("up"):
    counter+=1
    st.write(counter)


st.header("With Session State")

if "increase" not in st.session_state:
    st.session_state.increase=0
st.write(st.session_state.increase)

if st.button("add"):
    st.write(st.session_state.increase)
    st.session_state.increase+=1
# even after the rerunning the values are stored in the session state variable name increase
# we will get this clear cache option in the menu bar also

if st.button("reset"):
    st.session_state.old_val=st.session_state.increase
    st.session_state.increase=0

if "old_val" not in st.session_state:
    st.session_state.old_val=0
st.write("previous value:",st.session_state.old_val-1)

st.sidebar.write(st.session_state)