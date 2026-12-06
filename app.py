
import streamlit as st
from PIL import Image
from predict import predict_disease

st.set_page_config(
    page_title="Smart Agriculture System",
    page_icon="🌱",
    layout="wide"
)

st.title("🌱 AI-Based Smart Agricultural System")
st.subheader("Plant Disease Detection and Management")

st.write(
    "An AI-powered system to help farmers identify "
    "plant diseases using captured leaf images."
)

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Go to",
    ["Home", "Pest Detection", "Recommendations", "About"]
)

# HOME PAGE
if page == "Home":

    st.header("Welcome to Smart Agriculture")

    st.image(
        "https://images.unsplash.com/photo-1500382017468-9049fed747ef?w=1200",
        use_container_width=True
    )

    st.markdown("""
    ### Our Project Features

    - Multiple crop support
    - AI-based plant disease detection
    - Live camera image capture
    - Disease identification
    - Pest management recommendations
    """)

# PEST DETECTION PAGE
elif page == "Pest Detection":

    st.header("🌱 Plant Disease Detection")

    st.write(
        "Capture a clear image of a plant leaf using your camera."
    )

    crop = st.text_input(
        "Enter Crop Name",
        placeholder="Example: Tomato, Potato, Apple"
    )

    captured_image = st.camera_input("📸 Capture your plant image")

    if captured_image is not None:

        st.success("Image captured successfully!")

        st.image(
            captured_image,
            caption="Captured Plant Image",
            use_container_width=True
        )

        if st.button("Analyse Image"):

            if crop.strip():

                with st.spinner("AI is analysing your plant image..."):

                    image = Image.open(captured_image).convert("RGB")

                    disease, confidence = predict_disease(image)

                st.success("Analysis completed!")

                st.subheader("AI Detection Result")

                st.write("**Entered Crop:**", crop)

                st.write(
                    "**Predicted Category:**",
                    disease.replace("___", " - ").replace("_", " ")
                )

                st.metric(
                    "Model Confidence",
                    f"{confidence:.2f}%"
                )

                st.warning(
                    "This is an AI prediction, not a confirmed diagnosis. "
                    "Check the result with an agricultural expert."
                )

            else:
                st.warning("Please enter the crop name.")

# RECOMMENDATIONS PAGE
elif page == "Recommendations":

    st.header("🌿 Plant Disease Management")

    st.write(
        "Suitable disease management recommendations "
        "will be added in the next stage."
    )

    st.info(
        "We will connect disease-specific recommendations next."
    )

# ABOUT PAGE
elif page == "About":

    st.header("About Our Project")

    st.write("""
    This project uses Artificial Intelligence and image
    classification to identify plant diseases and help
    farmers understand possible crop problems.

    The current AI model is trained using the PlantVillage dataset.
    """)

st.divider()

st.caption(
    "Engineering Mini Project | Smart Agriculture System"
)
