import streamlit as st
import spacy

st.title("Forms")

# we can use this when we have to work with the dataset and we dont want that dataser to load again and again
# @st.cache(allow_output_mutation=True)
# mpstly they are helpful in model deployment
# st.cache_resource ensures load_model() runs once per session, not every page rerun.
@st.cache_resource
def load_model():
    return spacy.load("en_core_web_sm")

nlp = load_model()

def extract_entities(entity_types, text):
    doc = nlp(text)
    results = []
    for ent in doc.ents:
        if ent.label_ in entity_types:
            results.append((ent.text, ent.label_))
    return results


st.header("Without Forms")
# Sidebar for selecting entity types
st.sidebar.header("Params")
ent_types = st.sidebar.multiselect(
    "Select the entities you want to extract",
    ['PERSON', 'ORG', 'GPE']
)

# Text area for input
text = st.text_area(
    "Sample text",
    "James enjoys watching basketball in the Google stadium"
)

# Extract and display entities
st.write(extract_entities(ent_types, text))
#  here without forms we encounter that everytime we use change in the input it reload the whole page
# so it is making the page to work slow hence we need input forms where it doesnt reload the page again and again 

    