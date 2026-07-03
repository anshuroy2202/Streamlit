import spacy
import streamlit as st
from tutorial_3_1 import extract_entities
# Streamlit doesn’t just import the Python file like normal Python. Streamlit runs every line of imported code in the current session context.
# So the moment you import nlp (which triggers load_model()), it executes in your main page session, even if you haven’t “submitted” anything yet. That’s why it looks like the model is “appearing automatically” and the main page is using the same app instance
#  so only functio is imported

# Sidebar form
form1 = st.sidebar.form(key="Options")
form1.header("Entity Extraction Parameters")

# Expanded entity type options
entity_options = ['PERSON', 'ORG', 'GPE', 'LOC', 'DATE', 'PRODUCT', 'EVENT', 'WORK_OF_ART', 'LAW', 'MONEY', 'QUANTITY', 'TIME']

ent_types = form1.multiselect(
    "Select the entities you want to extract",
    entity_options,
    default=['PERSON', 'ORG', 'GPE']  # default selection
)

submit = form1.form_submit_button("Extract Entities")

# Main content
if submit:
    text = st.text_area(
        "Enter text to extract entities from",
        """James enjoys watching basketball in the Google stadium. 
        Last week, he visited New York for a tech conference organized by OpenAI. 
        He bought an iPhone 15 Pro and also read 'Deep Learning with Python'. 
        The conference was held on 24th January 2026 and included discussions on AI, ML, and NLP."""
    )

    results = extract_entities(ent_types, text)
    
    if results:
        st.subheader("Extracted Entities")
        st.sidebar.write(results)
        for ent_text, ent_label in results:
            st.write(f"**{ent_label}** : {ent_text}")
    else:
        st.info("No entities found for the selected types.")
