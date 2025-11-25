import streamlit as st
import math

st.set_page_config(page_title="Scientific Calculator", layout="centered")
st.title("Scientific Calculator")

# ---------------- SESSION STATE ----------------
if "display" not in st.session_state:
    st.session_state.display = ""
if "history" not in st.session_state:
    st.session_state.history = []
if "shift" not in st.session_state:
    st.session_state.shift = False
if "power" not in st.session_state:
    st.session_state.power = True


# ---------------- POWER ON/OFF ----------------
if st.button("ON / OFF"):
    st.session_state.power = not st.session_state.power
    if not st.session_state.power:
        st.session_state.display = ""

if not st.session_state.power:
    st.warning("Calculator is OFF")
    st.stop()


# ---------------- DISPLAY ----------------
display = st.text_input(
    "",
    value=st.session_state.display,
    key="display_input",
    label_visibility="hidden"
)


# ---------------- SHIFT BUTTON ----------------
if st.button("Shift"):
    st.session_state.shift = not st.session_state.shift


# ---------------- BUTTON GRID ----------------
rows = [
    ["7", "8", "9", "/", "sin" if not st.session_state.shift else "asin"],
    ["4", "5", "6", "*", "cos" if not st.session_state.shift else "acos"],
    ["1", "2", "3", "-", "tan" if not st.session_state.shift else "atan"],
    ["0", ".", "=", "+", "sqrt"],
    ["(", ")", "^", "log", "ln"],
    ["exp", "%", "abs", "floor", "ceil"],
]


# ---------------- PROCESS BUTTON PRESS ----------------
def press(key):
    if key == "=":
        try:
            exp = st.session_state.display

            conv = {
                "sin": "math.sin", "cos": "math.cos", "tan": "math.tan",
                "asin": "math.asin", "acos": "math.acos", "atan": "math.atan",
                "log": "math.log10", "ln": "math.log",
                "sqrt": "math.sqrt",
                "exp": "math.exp",
                "abs": "abs",
                "floor": "math.floor",
                "ceil": "math.ceil"
            }

            for k, v in conv.items():
                exp = exp.replace(k, v)

            result = str(eval(exp))

            st.session_state.history.append(f"{exp} = {result}")
            st.session_state.display = result

        except:
            st.session_state.display = "Error"

    else:
        if key == "^":
            st.session_state.display += "**"
        else:
            st.session_state.display += key


# ---------------- RENDER BUTTON GRID ----------------
for row in rows:
    cols = st.columns(5)
    for i, key in enumerate(row):
        if cols[i].button(key, use_container_width=True):
            press(key)


# ---------------- CLEAR + HISTORY ----------------
col1, col2 = st.columns(2)

if col1.button("Clear"):
    st.session_state.display = ""

if col2.button("History"):
    st.write("### History (latest 10):")
    for h in st.session_state.history[-10:]:
        st.write(h)
