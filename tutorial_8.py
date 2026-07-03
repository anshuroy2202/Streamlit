import streamlit as st
import glob  # it is used to load bunch of files into the memory easily

 
st.title("Demo Image Grid Display")

# checking the folder existence
import os
st.sidebar.write("Images exists:", os.path.exists("images"))

if os.path.exists("images"):
    st.sidebar.write("Files:", os.listdir("images"))


def load_images():
    image_files = glob.glob("images/**/*.png", recursive=True)
    st.write(len(image_files))
    manuscripts=[]
    dates=[]
    for image_file in image_files:

        if " " in image_file:
            parts=image_file.split(" ")
            # st.write(parts[2][:-4])
            if parts[2][:-4] not in manuscripts:
                manuscripts.append(parts[2][:-4])
            
            if parts[1] not in dates:
                dates.append(parts[1])
        else:
            # st.write(image_file[:-3])
            # "edunet_ibm_server_issue.png"
            if image_file[:-3] not in manuscripts:
                manuscripts.append(image_file[:-3])
                dates.append('')

    manuscripts.sort()
    st.write('manuscripts:',manuscripts)
    st.write('dates:',dates)
    return image_files,manuscripts,dates


image_files,manuscripts,dates=load_images()

st.sidebar.subheader("User options")
input_date=st.sidebar.multiselect("Choose date",dates)
input_manuscript=st.sidebar.multiselect("Choose manuscript",manuscripts)


#  here we storing  images according to the user inputs
view_images=[]
for image in image_files:
    # multiple manuscripts can be selected so we have to store all those images
    for manuscript in input_manuscript:
        if manuscript in image:
            view_images.append(image)

st.write("input manuscripts:",input_manuscript)

st.write('view_images:',view_images)
# we are displaying in the grids of n images
n=st.sidebar.number_input("Select Grid Width",1,5,3)  #(min,max.default)

groups=[]
for i in range(0,len(view_images),n):
    groups.append(view_images[i:i+n])  # subsets like they are added
st.write('groups:',groups)


cols=st.columns(n)
for group in groups:
    # cols=st.columns(n)
    for i,image_file in enumerate(group):

        cols[i].image(image_file)
        cols[i].write(image_file)





# Yes. And I’ll say it plainly so it sticks.

# **`glob` does NOT create files. It only READS what already exists.**

# That’s it.

# ---

# ## What `glob` actually does

# `glob`:

# * scans a directory
# * matches filenames using patterns
# * returns a **list of existing files**

# If the folder is empty → it returns `[]`
# No errors. No warnings. Just **nothing**.

# Example:

# ```python
# glob.glob("images/*.jpg")
# ```

# Means:

# > “List all files that already exist in `images/` and end with `.jpg`”

# If there are no such files → length is `0`

# ---

# ## What `glob` does NOT do

# Let’s kill these assumptions right now:

# ❌ It does **not** load files into memory automatically
# ❌ It does **not** generate files
# ❌ It does **not** download images
# ❌ It does **not** read from the internet
# ❌ It does **not** search outside the given path

# ---

# ## Minimal working example (no excuses)

# Folder structure MUST be:

# ```
# streamlit/
# │
# ├── tutorial.py
# └── images/
#     ├── img1.jpg
#     ├── img2.jpg
# ```

# Code:

# ```python
# import glob
# import streamlit as st

# files = glob.glob("images/*.*")
# st.write(files)
# ```

# If this prints `[]` → **images are NOT there**.

# ---

# ## One last blunt truth

# Your mistake was not with `glob`.
# Your mistake was assuming code can read files that **don’t exist**.

# Once you accept that, everything else becomes easy.

# If you want next:

# * image grid with `st.columns`
# * dynamic rows
# * fallback when folder is empty

# Say the word.

