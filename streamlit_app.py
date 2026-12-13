
import streamlit as st
import time

from PIL import Image, ImageOps

from src import predict
from src.recommendations import get_recommendations


# -------------------------------
# PAGE CONFIGURATION
# -------------------------------

st.set_page_config(
    page_title="ReMake AI",
    page_icon="♻️",
    layout="wide"
)


# -------------------------------
# LOAD MODEL
# -------------------------------

@st.cache_resource
def load_predictor():
    predict._load_models()
    return predict


predictor = load_predictor()


# -------------------------------
# HEADER
# -------------------------------

st.title("♻️ ReMake AI")

st.subheader(
    "Intelligent DIY Project Recommendation System"
)

st.write(
    "Transform waste into something useful! "
    "Upload an image of a recyclable material "
    "and discover creative DIY projects."
)

st.caption(
    "Your uploaded image is processed locally by this demo. "
    "It is not saved by the application."
)


# -------------------------------
# IMAGE UPLOAD
# -------------------------------

left, right = st.columns(2)

with left:

    st.header("1. Scan Your Material")

    tab_upload, tab_camera = st.tabs(
        ["Upload Image", "Use Camera"]
    )

    with tab_upload:

        uploaded = st.file_uploader(
            "Choose an image",
            type=["jpg", "jpeg", "png"]
        )

    with tab_camera:

        camera = st.camera_input(
            "Take a picture"
        )

    source = camera if camera is not None else uploaded

    image = None

    if source is not None:

        try:

            image = ImageOps.exif_transpose(
                Image.open(source)
            ).convert("RGB")

            st.image(
                image,
                caption="Selected Image",
                width=350
            )

        except Exception:

            st.error(
                "Unable to read image. "
                "Please upload a valid JPG or PNG."
            )

    analyse = st.button(
        "Analyse Material",
        type="primary",
        use_container_width=True
    )


# -------------------------------
# MATERIAL PREDICTION
# -------------------------------

with right:

    st.header("2. Detection Results")

    if analyse:

        if image is None:

            st.warning(
                "Please upload or capture an image first."
            )

        else:

            with st.spinner("Analysing material..."):

                start = time.time()

                result = predictor.analyze(image)

                seconds = round(
                    time.time() - start, 2
                )

            if result["status"] == "ok":

                st.success(
                    "Material detection completed!"
                )

                material = result["material"]

                confidence = result["confidence"]

                st.metric(
                    "Detected Material",
                    material.replace(
                        "_", " "
                    ).title()
                )

                st.metric(
                    "Confidence Score",
                    f"{confidence:.2%}"
                )

                st.write(
                    f"Processing time: {seconds} seconds"
                )

                if not result["is_confident"]:

                    st.warning(
                        "Low confidence prediction. "
                        "Please verify the material manually."
                    )

                st.subheader("Other Predictions")

                st.bar_chart(
                    result["all_predictions"]
                )

                # -------------------------------
                # MATERIAL CONFIRMATION
                # -------------------------------

                st.header("3. Confirm Material")

                class_names = predictor._class_names

                selected_material = st.selectbox(
                    "Select the correct material:",
                    options=class_names,
                    index=class_names.index(material)
                )

                confirmed = st.button(
                    "Confirm Material",
                    type="primary"
                )

                if confirmed:

                    st.session_state[
                        "confirmed_material"
                    ] = selected_material

                    st.success(
                        f"Confirmed: "
                        f"{selected_material.replace('_', ' ').title()}"
                    )

                    st.session_state[
                        "show_recommendations"
                    ] = True

            else:

                st.warning(
                    "Material detection unsuccessful."
                )


# -------------------------------
# DIY RECOMMENDATIONS
# -------------------------------

if st.session_state.get(
    "show_recommendations", False
):

    st.divider()

    st.header("4. DIY Project Recommendations")

    confirmed_material = st.session_state[
        "confirmed_material"
    ]

    recommendations = get_recommendations(
        [confirmed_material]
    )

    if recommendations:

        st.success(
            f"Projects for: "
            f"{confirmed_material.replace('_', ' ').title()}"
        )

        for project in recommendations:

            with st.container(border=True):

                st.subheader(project["name"])

                st.write(project["description"])

                col1, col2, col3 = st.columns(3)

                col1.metric(
                    "Compatibility",
                    f"{project['compatibility']:.0f}%"
                )

                col2.write(
                    f"Difficulty: {project['difficulty']}"
                )

                col3.write(
                    f"Time: {project['time']}"
                )

                st.caption(
                    f"Purpose: {project['purpose']}"
                )

    else:

        st.info(
            "No DIY projects are currently available "
            "for this material. More projects can be added later."
        )


# -------------------------------
# FOOTER
# -------------------------------

st.divider()

st.caption(
    "ReMake AI | Reuse • Recycle • Recreate"
)

