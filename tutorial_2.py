# print("2nd tutorial is being runned")
import streamlit as st

st.title("Layouts and Images")



def clean_text(text):
    text=text.replace('`',"").replace("-\n",'').replace("\n\n","&&***&&").replace('\n',' ').replace("&&***&&",'\n\n').strip()
    # "&&***&&" it is  used to replace next with the new lines beacause we wan the text into a nice paragaph way
    return text


#                   sidebar functions 

# st.sidebar("User Options")
# it is like the main function understand it is alonly cant be used
# hence ERROR !!!

st.sidebar.header("User Options")
r=st.sidebar.radio("Choose one scaling method",("MinMax","Standard"))
s=st.sidebar.slider("how many epochs you need?",1,100)
string=st.sidebar.text_input("Enter your name?","Ram dayal")
text=st.sidebar.text_area("Copy past your text")
st.sidebar.write(f"\nName:{string} epochs_need:{s} scaling_method:{r}")

btn=st.sidebar.button("Click me ")

if btn:
    st.write(f"Your chopied text:{text}")
    # here backtick are converthing those lines into the green so we need to clean it
    st.write(f"cleaned  text:{clean_text(text)}")



#               columns

st.header("Columns")
if btn:
    col1,col2=st.columns(2)

    col1.header("Original Text")
    col1.write(text)

    col2.header("Cleaned Text")
    col2.write(clean_text(text))

#                   expanded tag

# it works like the wrapper 

st.header("Expander")

if btn:
    col3,col4=st.columns(2)
    
    col1_exp=col3.expander("Original Text")    
    with col1_exp:
        # col1_exp.header("Original Text")
        col1_exp.write(text)

    col4_exp=col4.expander("Cleaned Text ")
    with col4_exp:
        # col4_exp.header("Cleaned Text")
        col4_exp.write(clean_text(text))



#           image 

st.sidebar.header("Image ")
st.sidebar.image("profile_pic.jpg",width=50)
'''
Why Streamlit doesn’t allow height

Streamlit preserves aspect ratio

Forcing height would distort images

Layout engine auto-scales height
'''
