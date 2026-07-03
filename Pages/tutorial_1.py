import streamlit as st

st.title("Streamlit Practice") # works as the title like "H" tag's
st.write("Hello Streamlit")    # normal text like p tag


#                         creating the button

# stores a state where it returns the boolean where by default it is having false boolean value
# we can use this button to call  a function same like the javascript
button1=st.button("click me") 

if button1:
    st.write("button1 is pressed")
else:
    st.write("button1 is not pressedr")


#                           checkboxes

st.header("Checkbox Section")
# same like the button only
# we can only use this for the yes or no conditions
checkboxes=st.checkbox("Do you like this app?")

# when you observe the carefully when checkbox is clicked then the button state is removed and setted the false not vice versa
st.write(f"{checkboxes}")

# order matters
# if button1:r
#     st.write("button1 is pressed")
# else:
#     st.write("button1 is not pressedr")



#                           radio button

st.header("Radio Section")

# By default, Streamlit st.radio() selects the first option.
radio_btn=st.radio(
    'what"s you gender?',
    ('male','female','other') # tuple is used where duplication is not allowed
)

if radio_btn=='male':
    st.write("your gender is ",radio_btn)
elif radio_btn=='female':
    st.write("your gender is ",radio_btn)
else:
    st.write("your gender is ",radio_btn)


#                   selectbox

st.header("Select Box")
# By default, Streamlit st.selectbox() selects the first option.
select=st.selectbox(
    "Which country you belongs to?",
    ("India","Canada","USA")
)
btn=st.button("Check Selctbox")
if not btn:
    st.write(f"Default value:{select}")
else:
    st.write(f"You choosed:{select}")


#                   multiple selectbox

st.header("Multi select Box")
multi=st.multiselect(
    "what are the animals you like?",
    ['lion','bear','parrot','goat']
)
if multi:
    st.write(multi)
else:
    st.write("not selected any")
# multi stores the list where keys tells what position they selected that option/values
# order of input where we can say the order also tells the importance of the animals favourtis will be displayed


#           slider section

st.header("slider section")
epochs=st.slider(
    "How many epochs?",
     1,100,10  # start,end,step
    )
if epochs:
    st.write(epochs)
else:
    st.write("not selected any")



#                   text input

st.header("Text Input")
# question, deafult name 
text=st.text_input("What is you name?",'xxxx-Bacchan') 
if text:
    st.write("You name:",text)
else:
    st.write("You have not texted")

#           numeric input

num=st.number_input("What is your name",1)
if num:
    st.write("You age:",num)
else:
    st.write("You have not entered your name")


#           long block os text

st.header("text area section")
txt=st.text_area(r"'2026-01-31 23:36:14.289 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.'")
if txt:
    st.write(txt)
else:
    st.write("Nothing present in the text area")

#  here enter-> next line so use ctrl+enter to prceed







# as we make changes it will reloads them which means it dynamically loading
# press R to refresh