# import streamlit as st
# from st_link_analysis import st_link_analysis, NodeStyle, EdgeStyle
# import json

# st.set_page_config(layout="wide")

# # Load your network data
# with open('./network.json', 'r') as f:
#     elements = json.load(f)

# # Define node styles (positional arguments only!)
# node_styles = [
#     NodeStyle("PERSON", "#309A60", "name", "person"),
#     NodeStyle("COMPANY", "#2A629A", "name", "business")
# ]

# # Define edge styles
# edge_styles = [
#     EdgeStyle("FOUNDER", labeled=True, directed=True),
#     EdgeStyle("CEO", labeled=True, directed=True),
#     EdgeStyle("EMPLOYEE", labeled=True, directed=True),
#     EdgeStyle("PARTNER", labeled=True, directed=True)
# ]

# # Define layout
# layout = {
#     "name": "cose",
#     "animate": "end",
#     "nodeDimensionsIncludeLabels": False
# }

# # Render the graph
# st_link_analysis(
#     elements,
#     node_styles=node_styles,
#     edge_styles=edge_styles,
#     layout=layout,
#     key="xyz"
# )

import streamlit as st
from st_link_analysis import st_link_analysis, NodeStyle, EdgeStyle
import json

st.set_page_config(layout="wide")

# Load JSON
with open('./network.json', 'r') as f:
    elements = json.load(f)

# Map your node types to colors
node_styles = [
    NodeStyle("PERSON", "#2A629A", "name"),      # PERSON = blue
    NodeStyle("BUSINESS", "#309A60", "name")     # BUSINESS = green
]

edge_styles = [
    EdgeStyle("FOUNDER", labeled=True, directed=True),
    EdgeStyle("CEO", labeled=True, directed=True),
    EdgeStyle("EMPLOYEE", labeled=True, directed=True),
    EdgeStyle("PARTNER", labeled=True, directed=True)
]

layout = {"name": "cose", "animate": "end", "nodeDimensionsIncludeLabels": False}

# Display network
st_link_analysis(
    elements,
    node_styles=node_styles,
    edge_styles=edge_styles,
    layout=layout,
    key="xyz"
)
