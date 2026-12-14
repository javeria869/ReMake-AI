import streamlit as st
from PIL import Image, ImageOps

from src import predict
from src.recommendations import get_recommendations, DIY_PROJECTS, ALTERNATIVES
from src.history import load_history, save_project, remove_project

st.set_page_config(page_title="ReMake AI", page_icon="♻️", layout="wide")


@st.cache_resource
def load_predictor():
    predict._load_models()
    return predict


def label(name):
    return name.replace("_", " ").title()


predictor = load_predictor()

st.title("♻️ ReMake AI")
st.subheader("Intelligent DIY Project Recommendation System")
st.write("Upload an image of a recyclable material and discover DIY projects.")
st.caption("Your image is not saved by the application.")

left, right = st.columns(2)

# 1. Image input
with left:
    st.header("1. Scan Your Material")
    tab_upload, tab_camera = st.tabs(["Upload Image", "Use Camera"])
    with tab_upload:
        uploaded = st.file_uploader("Choose an image", type=["jpg", "jpeg", "png"])
    with tab_camera:
        camera = st.camera_input("Take a picture")

    source = camera if camera is not None else uploaded

    # A new photo clears the old result
    key = source.file_id if source else None
    if st.session_state.get("image_key") != key:
        st.session_state.pop("result", None)
        st.session_state["image_key"] = key

    image = None
    if source is not None:
        try:
            image = ImageOps.exif_transpose(Image.open(source)).convert("RGB")
            st.image(image, caption="Selected Image", width=350)
        except Exception:
            st.error("Unable to read image. Please upload a valid JPG or PNG.")

    analyse = st.button("Analyse Material", type="primary", use_container_width=True)

# 2. Prediction
with right:
    st.header("2. Detection Results")
    if analyse:
        if image is None:
            st.warning("Please upload or capture an image first.")
        else:
            with st.spinner("Analysing..."):
                result = predictor.analyze(image)
                try:
                    result["object"] = predictor.identify_object(image)
                except Exception:
                    result["object"] = None  # e.g. no internet on first run
                st.session_state["result"] = result

    result = st.session_state.get("result")
    if result:
        material = result["material"]
        st.metric("Detected Material", label(material))

        if result["object"] and result["object"][1] >= 0.50:
            st.write(f"Object looks like: {result['object'][0]}")

        st.metric("Confidence Score", f"{result['confidence']:.2%}")
        if not result["is_confident"] or material == "trash":
            st.warning("Not a reliable reusable material. Please select it manually.")
        else:
            st.info("If this is wrong, correct it in step 3 below.")
        st.bar_chart(result["all_predictions"])

# 3. Confirm materials (also works without a photo)
st.header("3. Confirm Your Materials")
result = st.session_state.get("result")
options = [c for c in predictor._class_names if c != "trash"]
default = []
if result and result["is_confident"] and result["material"] in options:
    default = [result["material"]]

materials = st.multiselect(
    "Select every material you have:",
    options,
    default=default,
    format_func=label,
    key=f"materials_{st.session_state.get('image_key')}_{default}",
)

# 4. Recommendations
st.header("4. DIY Project Recommendations")
c1, c2, c3 = st.columns(3)
difficulty = c1.selectbox("Difficulty", ["Any", "Easy", "Medium"])
minutes = c2.selectbox("Time available (minutes)", ["Any", 15, 30, 45, 60, 90])
purpose = c3.selectbox("Purpose", ["Any"] + sorted({p["purpose"] for p in DIY_PROJECTS}))

recommendations = get_recommendations(
    materials,
    None if difficulty == "Any" else difficulty,
    None if minutes == "Any" else minutes,
    None if purpose == "Any" else purpose,
)

if not materials:
    st.info("Select at least one material to see projects.")
elif not recommendations:
    st.info("No projects match these filters.")

for p in recommendations:
    with st.container(border=True):
        st.subheader(p["name"])
        a, b, c, d = st.columns(4)
        a.metric("Compatibility", f"{p['compatibility']}%")
        b.metric("Eco-Score", f"{p['eco_score']}/100")
        c.write(f"Difficulty: {p['difficulty']}")
        d.write(f"Time: {p['minutes']} minutes")
        st.caption(f"Purpose: {p['purpose']}")

        if p["missing"]:
            st.write("Missing materials: " + ", ".join(label(m) for m in p["missing"]))
        for s in p["supplies"]:
            alt = ALTERNATIVES.get(s)
            st.write(f"New supply: {s}" + (f" (alternative: {alt})" if alt else ""))

        with st.expander("Step-by-step instructions"):
            for i, step in enumerate(p["steps"], 1):
                st.write(f"{i}. {step}")

        st.button("Save project", key=f"save_{p['name']}",
                  on_click=save_project, args=(p["name"],))

# Saved projects
with st.sidebar:
    st.header("Saved Projects")
    saved = load_history()
    if not saved:
        st.write("Nothing saved yet.")
    for name in saved:
        project = next((p for p in DIY_PROJECTS if p["name"] == name), None)
        if project:
            with st.expander(name):
                for i, step in enumerate(project["steps"], 1):
                    st.write(f"{i}. {step}")
                st.button("Remove", key=f"remove_{name}",
                          on_click=remove_project, args=(name,))

st.divider()
st.caption("ReMake AI | Reuse • Recycle • Recreate")