import streamlit as st
import pandas as pd
# import streamlit_pandas as sp


# st.title("Using Pandas")

@st.cache_data
def load_dataset():
    df=pd.read_csv('Titanic-Dataset.csv')
    return df

data=load_dataset()
st.write(data)  # by default it is having some filterings like sorting searching


# Think first. What was streamlit_pandas doing for you?
# It auto-generated filter widgets and applied them to a DataFrame. Nothing magical. You can do the same manually with plain Streamlit.
# it is created on the sidebar

# creating a own filters
# create_data={
#     "Sex":"multiselect" # select
# }
# all_widgets=sp.create_widgets(data,create_data,ignore_columns=['PassengerId'])
# res=sp.filter_df(data,all_widgets)
# st.write(res)

# if we have streamlit-pndas then we dont need to write this long code above 3 lines code is enough

st.header("Pandas Filtering without streamlit_pandas")

filtered_data = data.copy()

st.sidebar.header("Filters")

for col in filtered_data.columns:
    # skip ID-like columns if you want
    if col == "PassengerId":
        continue

    if filtered_data[col].dtype == "object":
        options = filtered_data[col].dropna().unique()
        selected = st.sidebar.multiselect(
            col,
            options=options,
            default=options
        )
        filtered_data = filtered_data[filtered_data[col].isin(selected)]

    elif filtered_data[col].dtype in ["int64", "float64"]:
        min_val = float(filtered_data[col].min())
        max_val = float(filtered_data[col].max())
        selected_range = st.sidebar.slider(
            col,
            min_val,
            max_val,
            (min_val, max_val)
        )
        filtered_data = filtered_data[
            filtered_data[col].between(*selected_range)
        ]

st.write(filtered_data)