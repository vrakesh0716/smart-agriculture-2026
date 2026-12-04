
import streamlit as st
from PIL import Image

st.set_page_config(
    page_title="Smart Agriculture System",
    page_icon="🌱",
    layout="wide"
)

st.title("🌱 AI-Based Smart Agricultural System")
st.subheader("Pest Detection and Pesticide Recommendation")

st.write(
    "An AI-powered system to help farmers identify "
    "crop pests and find suitable pest management methods."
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
    - AI-based pest detection
    - Crop image upload
    - Pest management recommendations
    - Detection history
    """)

# PEST DETECTION PAGE
elif page == "Pest Detection":

    st.header("🌱 Universal Crop Image Upload")

    st.write(
        "Upload an image of any crop, fruit, vegetable or plant."
    )

    crop = st.text_input(
        "Enter Crop / Vegetable / Fruit Name",
        placeholder="Example: Tomato, Rice, Mango, Onion"
    )

    uploaded_file = st.file_uploader(
        "Upload your plant image",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded_file is not None:

        image = Image.open(uploaded_file).convert("RGB")

        st.image(
            image,
            caption="Uploaded Plant Image",
            use_container_width=True
        )

        st.success("Image uploaded successfully!")

        if crop:
            st.write("Selected plant:", crop)

        if st.button("Analyse Image"):

            if crop.strip():
                st.info(
                    "Image received successfully. "
                    "AI detection will be connected after model training."
                )
            else:
                st.warning(
                    "Please enter the crop or plant name."
                )

# RECOMMENDATIONS PAGE
elif page == "Recommendations":

    st.header("🌿 Pest Management Recommendations")

    st.write(
        "This section will display suitable pest management "
        "recommendations after AI detection."
    )

    st.info("AI recommendations will be added after model training.")

# ABOUT PAGE
elif page == "About":

    st.header("About Our Project")

    st.write("""
    This project uses Artificial Intelligence and image
    classification to identify agricultural pests and
    help farmers manage crop pest problems.
    """)

st.divider()

st.caption(
    "Engineering Mini Project | Smart Agriculture System"
)
