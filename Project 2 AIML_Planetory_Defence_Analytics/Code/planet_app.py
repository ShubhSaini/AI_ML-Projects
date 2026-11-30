
import streamlit as st
import joblib
import os
import pandas as pd
import numpy as np
import base64
from pathlib import Path

# -----------------------------------
# PAGE CONFIGURATION
# -----------------------------------

st.set_page_config(
    page_title="Asteroid Prediction App",
    page_icon="☄️",
    layout="wide"
)

# -----------------------------------
# BACKGROUND DESIGN
# -----------------------------------

background_path = Path(r"C:\Users\shubham.saini\Desktop\Data_science\Projects\Project 2 AIML_Planetory_Defence_Analytics\assets\img2.png")

if background_path.exists():

    with open(background_path, "rb") as image_file:
        encoded_image = base64.b64encode(
            image_file.read()
        ).decode()

    st.markdown(
        f"""
        <style>
        .stApp {{
            background-image:
                linear-gradient(
                    rgba(5, 12, 30, 0.65),
                    rgba(5, 12, 30, 0.78)
                ),
                url("data:image/png;base64,{encoded_image}");
            background-size: cover;
            background-position: center;
            background-attachment: fixed;
        }}
        /* Transparent top header */
        [data-testid="stHeader"] {{
            background: transparent !important;
        }}
        /* Make sidebar transparent */
        [data-testid="stSidebar"] {{
            background: transparent !important;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )

# -----------------------------------
# LOAD TRAINED MODELS
# -----------------------------------

@st.cache_resource
def load_models():

    pha_model = joblib.load(
        r"C:\Users\shubham.saini\Desktop\Data_science\Projects\Project 2 AIML_Planetory_Defence_Analytics\Code\models\best_pha_classifier.joblib"
    )

    diameter_model = joblib.load(
        r"C:\Users\shubham.saini\Desktop\Data_science\Projects\Project 2 AIML_Planetory_Defence_Analytics\Code\models\best_diameter_regressor.joblib"
    )

    return pha_model, diameter_model


# Load models
pha_model, diameter_model = load_models()


# -----------------------------------
# HOME PAGE / APPLICATION NAVIGATION
# -----------------------------------

if "start_app" not in st.session_state:
    st.session_state.start_app = False



# -----------------------------------
# HOME PAGE DESIGN
# -----------------------------------

if not st.session_state.start_app:

    # Custom CSS
    st.markdown(
        """
        <style>

        .hero-title {
            text-align: center;
            font-size:  fifty;
            font-size: 48px;
            font-weight: 800;
            color: white;
            padding-top: 35px;
        }

        .hero-subtitle {
            text-align: center;
            font-size: 20px;
            color: #c5d9f2;
            margin-bottom: 35px;
        }

        .feature-card {
            background: rgba(8, 25, 55, 0.82);
            border: 1px solid rgba(100, 170, 255, 0.5);
            border-radius: 16px;
            padding: 25px;
            min-height: 170px;
            text-align: center;
            margin-bottom: 20px;
        }

        .feature-card h3 {
            color: #67c7ff;
            font-size: 23px;
        }

        .feature-card p {
            color: #e0eaff;
            font-size: 16px;
        }

        .about-card {
            background: rgba(8, 25, 55, 0.85);
            border: 1px solid rgba(100, 170, 255, 0.4);
            border-radius: 15px;
            padding: 22px;
            margin-top: 25px;
            color: white;
        }

        div.stButton > button {
            display: block;
            margin: auto;
            background: linear-gradient(90deg, #087cf0, #00b4ff);
            color: white;
            border: none;
            border-radius: 12px;
            padding: 12px 35px;
            font-size: 19px;
            font-weight: bold;
        }

        div.stButton > button:hover {
            background: linear-gradient(90deg, #005dcc, #008edb);
            color: white;
            border: none;
        }

        </style>
        """,
        unsafe_allow_html=True
    )

    # Main heading
    st.markdown(
        """
        <div class="hero-title">
            ☄️ Asteroid Prediction System
        </div>

        <div class="hero-subtitle">
            Machine Learning-based asteroid analysis and prediction
        </div>
        """,
        unsafe_allow_html=True
    )

    # Feature cards
    col1, col2 = st.columns(2)

    with col1:

        st.markdown(
            """
            <div class="feature-card">
                <h3>🛡️ PHA Classification</h3>
                <p>
                    Predict whether an asteroid is
                    potentially hazardous using
                    Machine Learning.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:

        st.markdown(
            """
            <div class="feature-card">
                <h3>📏 Diameter Prediction</h3>
                <p>
                    Estimate the diameter of an
                    asteroid in kilometres using
                    a trained regression model.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    # Start button
    st.write("")

    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:

        if st.button("🚀 Start Prediction", use_container_width=True):

            st.session_state.start_app = True
            st.rerun()

    # About section
    st.markdown(
        """
        <div class="about-card">
            <h4>ℹ️ About This Application</h3>
            <p>
                This application uses trained Machine Learning
                models to analyse asteroid characteristics
                and generate predictions.
            </p>
            <p>
               <b>Dataset:</b> NASA Small-Body Database
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.write("")





# PREDICTION DASHBOARD
else:

    st.sidebar.title("Navigation")

    page = st.sidebar.radio(
        "Select Prediction Task",
        [
            "PHA Classification",
            "Diameter Prediction"
        ]
    )

    if st.sidebar.button("Back to Home"):

        st.session_state.start_app = False
        st.rerun()

    # -----------------------------------
    # PAGE SELECTION
    # -----------------------------------

    if page == "PHA Classification":
        st.header("Potentially Hazardous Asteroids (PHAs)")
        st.write(
            "Enter the asteroid's physical and orbital characteristics."
        )
        # Input fields
        with st.form("pha_form"):
            col1, col2 = st.columns(2)
            with col1:
                H = st.number_input(
                    "Absolute Magnitude (H)",
                    min_value=-5.0,
                    max_value=35.0,
                    value=20.0
                )

                albedo = st.number_input(
                    "Albedo",
                    min_value=0.0,
                    max_value=1.0,
                    value=0.15
                )

                e = st.number_input(
                    "Orbital Eccentricity (e)",
                    min_value=0.0,
                    max_value=5.0,
                    value=0.1
                )

                a = st.number_input(
                    "Semi-major Axis (AU)",
                    min_value=0.0,
                    value=2.5
                )

                i = st.number_input(
                    "Inclination (degrees)",
                    min_value=0.0,
                    max_value=180.0,
                    value=10.0
                )

            with col2:
                n = st.number_input(
                    "Mean Motion",
                    min_value=0.0,
                    value=0.2
                )

                per_y = st.number_input(
                    "Orbital Period (years)",
                    min_value=0.0,
                    value=4.0
                )

                om = st.number_input(
                    "Longitude of Ascending Node (degrees)",
                    min_value=0.0,
                    max_value=360.0,
                    value=100.0
                )

                w = st.number_input(
                    "Argument of Perihelion (q) (degrees)",
                    min_value=0.0,
                    max_value=360.0,
                    value=150.0
                )

                ma = st.number_input(
                    "Mean Anomaly (degrees)",
                    min_value=0.0,
                    max_value=360.0,
                    value=200.0
                )

            submit = st.form_submit_button("Predict PHA")
        
        # -----------------------------------
        # PHA PREDICTION
        # -----------------------------------

        if submit:
            # Convert angular values into radians
            om_rad = np.deg2rad(om)
            w_rad = np.deg2rad(w)
            ma_rad = np.deg2rad(ma)

            # Prepare input data
            input_data = pd.DataFrame([{
                'H': H,
                'albedo': albedo,
                'e': e,
                'a': a,
                'i': i,
                'n': n,
                'per_y': per_y,

                'om_sin': np.sin(om_rad),
                'om_cos': np.cos(om_rad),

                'w_sin': np.sin(w_rad),
                'w_cos': np.cos(w_rad),

                'ma_sin': np.sin(ma_rad),
                'ma_cos': np.cos(ma_rad)
            }])

            # Make prediction
            prediction = pha_model.predict(input_data)[0]

            # Get prediction probability for PHA = Y
            probabilities = pha_model.predict_proba(input_data)[0]
            class_labels = list(pha_model.classes_)
            pha_probability = probabilities[class_labels.index('Y')]

            # Display result
            st.subheader("Prediction Result")

            if prediction == 'Y':
                st.error("Potentially Hazardous Asteroid (PHA)")
            else:
                st.success("Not Classified as Potentially Hazardous (Non-PHA)")
            st.write(
                f"PHA Probability: {pha_probability * 100:.2f}%"
            )


    elif page == "Diameter Prediction":
            
        st.header("Asteroid Diameter Prediction")

        st.write(
            "Enter the asteroid's physical and orbital characteristics "
            "to estimate its diameter in kilometres."
        )

        # Input fields
        with st.form("diameter_form"):

            col1, col2 = st.columns(2)

            with col1:

                H = st.number_input(
                    "Absolute Magnitude (H)",
                    min_value=-5.0,
                    max_value=35.0,
                    value=15.0
                )

                albedo = st.number_input(
                    "Albedo",
                    min_value=0.0,
                    max_value=1.0,
                    value=0.15
                )

                e = st.number_input(
                    "Orbital Eccentricity (e)",
                    min_value=0.0,
                    max_value=5.0,
                    value=0.1
                )

                a = st.number_input(
                    "Semi-major Axis (a) - AU",
                    min_value=0.0,
                    value=2.5
                )

                q = st.number_input(
                    "Perihelion Distance (q) (AU)",
                    min_value=0.0,
                    value=2.0
                )

                ma = st.number_input(
                    "Mean Anomaly (degrees)",
                    min_value=0.0,
                    max_value=360.0,
                    value=200.0
                )            

            with col2:

                i = st.number_input(
                    "Inclination (degrees)",
                    min_value=0.0,
                    max_value=180.0,
                    value=10.0
                )

                n = st.number_input(
                    "Mean Motion (n)",
                    min_value=0.0,
                    value=0.2
                )

                per_y = st.number_input(
                    "Orbital Period (years)",
                    min_value=0.0,
                    value=4.0
                )

                om = st.number_input(
                    "Longitude of Ascending Node (degrees)",
                    min_value=0.0,
                    max_value=360.0,
                    value=100.0
                )

                w = st.number_input(
                    "Argument of Perihelion (q) (degrees)",
                    min_value=0.0,
                    max_value=360.0,
                    value=150.0
                )

            submit = st.form_submit_button("Predict Diameter")

        
        # -----------------------------------
        # DIAMETER PREDICTION
        # -----------------------------------

        if submit:

            # Convert angular values into radians
            om_rad = np.deg2rad(om)
            w_rad = np.deg2rad(w)
            ma_rad = np.deg2rad(ma)

            # Prepare input data
            input_data = pd.DataFrame([{
                'H': H,
                'albedo': albedo,
                'e': e,
                'a': a,
                'q': q,
                'i': i,
                'n': n,
                'per_y': per_y,

                'om_sin': np.sin(om_rad),
                'om_cos': np.cos(om_rad),

                'w_sin': np.sin(w_rad),
                'w_cos': np.cos(w_rad),

                'ma_sin': np.sin(ma_rad),
                'ma_cos': np.cos(ma_rad)
            }])

            # Make prediction
            predicted_diameter = diameter_model.predict(input_data)[0]

            # Display result
            st.subheader("Prediction Result")

            st.success(
                f"Predicted Asteroid Diameter: {predicted_diameter:.4f} km"
            )



        


