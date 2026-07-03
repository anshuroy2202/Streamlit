# #                       containers using 

# import streamlit as st

# st.title("Containers")

# containers=st.container()

# if "increase" not in st.session_state:
#     st.session_state.increase=0
#     containers.write(st.session_state.increase)

# add=st.button("add")

# if add:
#     containers.write(st.session_state.increase)
#     st.session_state.increase+=1

# if st.button("reset"):
#     st.session_state.old_val=st.session_state.increase
#     st.session_state.increase=0
#     st.write(add) #False
#     # when reset button is clicked automtically the other buttons wil become false

#     # add=True # to keep displaying
#     # st.write(add) #False  no use


# if "old_val" not in st.session_state:
#     st.session_state.old_val=0
# st.write("previous value:",st.session_state.old_val-1)


# st.sidebar.write(st.session_state)
# # {"old_val":29,"increase":15}


import streamlit as st

st.title("Containers")

containers = st.container()

# INIT STATE
if "increase" not in st.session_state:
    st.session_state.increase = 0

if "old_val" not in st.session_state:
    st.session_state.old_val = 0

# ADD BUTTON
if st.button("add"):
    st.session_state.increase += 1

# RESET BUTTON
if st.button("reset"):
    st.session_state.old_val = st.session_state.increase
    st.session_state.increase = 0

containers.write(st.session_state.increase)

st.write("previous value:", st.session_state.old_val)

st.sidebar.write(st.session_state)



'''
Think. Don’t rush. This is **not a bug**. This is **how Streamlit works**, and you’re mixing **UI state** with **Python variables** like a beginner.

Now read carefully.

---

## Core truth (engrave this in your head)

> **`st.button()` returns `True` ONLY in the run where it is clicked.
> On the very next rerun, it becomes `False`.**

Streamlit **reruns the whole script top → bottom** on **every interaction**.

---

## Why `add` becomes `False` after clicking `reset`

This line:

```python
add = st.button("add")
```

creates a **temporary boolean**, NOT state.

Scenario:

### Step 1: You click **Reset**

* `reset` button → `True`
* App reruns
* `add = st.button("add")` → ❌ **False** (you didn’t click it)

So this line:

```python
st.write(add)  # False
```

is **EXPECTED behavior**.

---

## This part is completely wrong 👇

```python
add = True  # to keep displaying
st.write(add)
```

That does **nothing**.

Why?

* You are changing a **local Python variable**
* Streamlit UI does NOT care
* Next rerun → it’s recalculated anyway

This is why you’re confused.

---

## Buttons are NOT stateful

Session State IS stateful

If you want `add` to **persist**, you must store it in `st.session_state`.

---

## Correct way (no sugarcoating)

### Fix your logic like this:

```python
import streamlit as st

st.title("Containers")

containers = st.container()

# INIT STATE
if "increase" not in st.session_state:
    st.session_state.increase = 0

if "old_val" not in st.session_state:
    st.session_state.old_val = 0

# ADD BUTTON
if st.button("add"):
    st.session_state.increase += 1

# RESET BUTTON
if st.button("reset"):
    st.session_state.old_val = st.session_state.increase
    st.session_state.increase = 0

containers.write(st.session_state.increase)

st.write("previous value:", st.session_state.old_val)

st.sidebar.write(st.session_state)
```

---

## Key rules you’re violating

❌ Expecting buttons to “stay True”
❌ Treating `st.button()` like a variable
❌ Overwriting logic after rerun
❌ Mixing UI behavior with Python assignment

---

## Final takeaway (important)

* **Buttons = events**
* **Session State = memory**
* Every click = full rerun
* Local variables die every rerun
* `st.session_state` survives

Until this clicks in your brain, Streamlit will feel “weird”.

If you want, I can now:

* Convert this into **callback-based buttons**
* Explain **why containers don’t behave like React**
* Show **how to simulate toggle buttons properly**

Say what you want next.
'''