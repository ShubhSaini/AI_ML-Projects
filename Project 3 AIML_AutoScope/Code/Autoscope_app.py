
import streamlit as st
import pandas as pd
import joblib
import os
import plotly

# Page configuration
st.set_page_config(
    page_title="AutoScope - Used Car Market Analysis",
    page_icon="🚗",
    layout="wide"
)

# Load saved models and preprocessing components
project_path = os.path.dirname(os.path.abspath(__file__))

artifact_path = os.path.join(
    project_path,
    'autoscope_artifacts.pkl'
)

artifacts = joblib.load(artifact_path)

# Extract individual components
regression_model = artifacts['regression_model']
regression_preprocessor = artifacts['regression_preprocessor']

cluster_preprocessor = artifacts['cluster_preprocessor']
pca_model = artifacts['pca_model']
kmeans_model = artifacts['kmeans_model']

segment_profiles = artifacts['segment_profiles']

brand_options = artifacts['brand_options']
model_options = artifacts['model_options']
transmission_options = artifacts['transmission_options']
fuel_options = artifacts['fuel_options']
visualization_data = artifacts['visualization_data']


# --------------------------------------------------
# WELCOME PAGE AND PAGE NAVIGATION
# --------------------------------------------------

import base64

# Create session state for page navigation
if "show_prediction" not in st.session_state:
    st.session_state.show_prediction = False


# Display welcome page
if not st.session_state.show_prediction:

    # --------------------------------------------------
    # LOAD BACKGROUND IMAGE
    # --------------------------------------------------

    image_path = os.path.join(
        os.path.dirname(project_path),
        "Assets",
        "autoscope_banner.jpg"
    )

    with open(image_path, "rb") as image_file:
        encoded_image = base64.b64encode(
            image_file.read()
        ).decode()


    # --------------------------------------------------
    # WELCOME PAGE STYLING
    # --------------------------------------------------

    st.markdown(
        f"""
        <style>

        /* Full-page background image */
        .stApp {{
            background-image:
                linear-gradient(
                    rgba(0, 0, 0, 0.65),
                    rgba(0, 0, 0, 0.65)
                ),
                url("data:image/jpeg;base64,{encoded_image}");

            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
            background-attachment: fixed;
        }}

        /* Make Streamlit top header transparent */
        header[data-testid="stHeader"] {{
            background: transparent !important;
        }}

        /* Make toolbar background transparent */
        [data-testid="stToolbar"] {{
            background: transparent !important;
        }}

        /* Keep main content transparent */
        [data-testid="stMain"] {{
            background: transparent !important;
        }}

        /* Main content spacing */
        .block-container {{
            padding-top: 4rem;
        }}

        /* Welcome heading */
        .welcome-title {{
            font-size: 55px;
            font-weight: 800;
            color: white;
            text-align: center;
            margin-bottom: 10px;
        }}

        .welcome-subtitle {{
            font-size: 23px;
            color: #E0E0E0;
            text-align: center;
            margin-bottom: 35px;
        }}

        .welcome-description {{
            font-size: 18px;
            color: white;
            text-align: center;
            line-height: 1.7;
            max-width: 850px;
            margin: auto;
        }}

        .feature-title {{
            color: white;
            font-size: 21px;
            font-weight: 700;
        }}

        .feature-description {{
            color: #E0E0E0;
            font-size: 15px;
        }}

        </style>
        """,
        unsafe_allow_html=True
    )

    # --------------------------------------------------
    # WELCOME CONTENT
    # --------------------------------------------------

    st.markdown(
        '<div class="welcome-title">AutoScope</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class="welcome-subtitle">
            Mapping the UK Used Car Market Using Machine Learning
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class="welcome-description">
            Welcome to AutoScope!<br><br>
            AutoScope uses machine learning to explore the UK
            used-car market, estimate vehicle prices, and identify
            vehicle segments based on their characteristics.
            Discover market trends, understand vehicle pricing,
            and explore different groups of used cars through
            data-driven insights.
        </div>
        """,
        unsafe_allow_html=True
    )

    st.divider()

    # --------------------------------------------------
    # PROJECT HIGHLIGHTS
    # --------------------------------------------------

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(
            """
            <div class="feature-title">
                📊 Market Insights
            </div>
            <div class="feature-description">
                Explore used-car market trends and
                understand the factors influencing prices.
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:
        st.markdown(
            """
            <div class="feature-title">
                💷 Price Prediction
            </div>
            <div class="feature-description">
                Estimate the market price of a used car
                using a machine learning model.
            </div>
            """,
            unsafe_allow_html=True
        )

    with col3:
        st.markdown(
            """
            <div class="feature-title">
                🚘 Vehicle Segmentation
            </div>
            <div class="feature-description">
                Discover groups of vehicles with
                similar characteristics using clustering.
            </div>
            """,
            unsafe_allow_html=True
        )

    st.divider()

    # --------------------------------------------------
    # GET STARTED BUTTON
    # --------------------------------------------------

    st.markdown(
        """
        <h3 style="text-align:center; color:white;">
            Explore the UK Used Car Market
        </h3>
        """,
        unsafe_allow_html=True
    )

    col1, col2, col3 = st.columns([1, 1, 1])

    with col2:
        if st.button(
            "Get Started →",
            type="primary",
            use_container_width=True
        ):
            st.session_state.show_prediction = True
            st.rerun()

    st.stop()




# Section: Vehicle Details
# st.divider()
st.header("Enter Vehicle Details")

st.write("Provide the vehicle information to estimate its market price.")

# Create three columns for a clean input layout
col1, col2, col3 = st.columns(3)

with col1:
    brand = st.selectbox(
        "Brand",
        options=brand_options
    )

    model = st.selectbox(
        "Model",
        options=model_options
    )

    year = st.number_input(
        "Manufacturing Year",
        min_value=1991,
        max_value=2020,
        value=2018,
        step=1
    )

with col2:
    mileage = st.number_input(
        "Mileage (miles)",
        min_value=0,
        max_value=323000,
        value=20000,
        step=1000
    )

    transmission = st.selectbox(
        "Transmission",
        options=transmission_options
    )

    fuelType = st.selectbox(
        "Fuel Type",
        options=fuel_options
    )

with col3:
    tax = st.number_input(
        "Annual Road Tax (£)",
        min_value=0,
        max_value=600,
        value=145,
        step=5
    )

    mpg = st.number_input(
        "Miles Per Gallon (MPG)",
        min_value=0.0,
        max_value=200.0,
        value=50.0,
        step=1.0
    )

    engineSize = st.number_input(
        "Engine Size (Litres)",
        min_value=0.1,
        max_value=7.0,
        value=1.5,
        step=0.1
    )

# Prediction button
predict_button = st.button(
    "Predict Car Price",
    type="primary"
)


# Section: Price Prediction and Market Segmentation

if predict_button:

    # Collect vehicle details into a DataFrame
    input_data = pd.DataFrame({
        'model': [model],
        'year': [year],
        'transmission': [transmission],
        'mileage': [mileage],
        'fuelType': [fuelType],
        'tax': [tax],
        'mpg': [mpg],
        'engineSize': [engineSize],
        'brand': [brand]
    })

    # Step 1: Predict vehicle price
    processed_input = regression_preprocessor.transform(input_data)

    predicted_price = regression_model.predict(processed_input)[0]

    # Step 2: Prepare data for clustering
    clustering_input = input_data.drop(columns=['model'])

    # Step 3: Apply clustering preprocessing
    processed_clustering_input = cluster_preprocessor.transform(
        clustering_input
    )

    # Step 4: Apply PCA transformation
    pca_input = pca_model.transform(processed_clustering_input)

    # Step 5: Predict cluster
    predicted_cluster = kmeans_model.predict(pca_input)[0]

    # Step 6: Retrieve the corresponding segment profile
    segment = segment_profiles[
        segment_profiles['Cluster'] == predicted_cluster
    ].iloc[0]

    # Display prediction results
    st.divider()
    st.header("AutoScope Prediction Results")

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            label="Estimated Car Price",
            value=f"£{predicted_price:,.2f}"
        )

    with col2:
        st.metric(
            label="Assigned Market Segment",
            value=segment['Segment_Name']
        )

    # Display segment details
    st.subheader("Market Segment Profile")

    st.write(f"**Typical Brand:** {segment['Typical_Brand']}")
    st.write(f"**Typical Model:** {segment['Typical_Model']}")
    st.write(f"**Typical Fuel:** {segment['Typical_Fuel']}")
    st.write(f"**Typical Transmission:** {segment['Typical_Transmission']}")

    st.write(f"**Median Year:** {segment['Median_Year']}")
    st.write(f"**Median Mileage:** {segment['Median_Mileage']:,.0f} miles")
    st.write(f"**Median Engine Size:** {segment['Median_Engine_Size']} L")
    st.write(f"**Median MPG:** {segment['Median_MPG']}")
    st.write(f"**Median Market Price:** £{segment['Median_Price']:,.0f}")
    st.write(f"**Typical Price Range:** {segment['Price_Range']}")


# Section: Interactive Market Visualisation

st.divider()
st.header("Interactive UK Used Car Market Visualisation")

st.write(
    "Explore how vehicles are grouped using PCA and t-SNE "
    "with different clustering algorithms."
)

# Select visualisation method and clustering algorithm
col1, col2 = st.columns(2)

with col1:
    visualization_method = st.selectbox(
        "Select Visualisation",
        ["PCA", "t-SNE"]
    )

with col2:
    clustering_algorithm = st.selectbox(
        "Select Clustering Algorithm",
        ["K-Means", "Hierarchical", "DBSCAN"]
    )

# Select the corresponding coordinates
if visualization_method == "PCA":
    coordinates = visualization_data['pca_coordinates']
    x_label = "Principal Component 1"
    y_label = "Principal Component 2"

else:
    coordinates = visualization_data['tsne_coordinates']
    x_label = "t-SNE Component 1"
    y_label = "t-SNE Component 2"

# Select the corresponding cluster labels
if clustering_algorithm == "K-Means":
    cluster_labels = visualization_data['kmeans_labels']

elif clustering_algorithm == "Hierarchical":
    cluster_labels = visualization_data['hierarchical_labels']

else:
    cluster_labels = visualization_data['dbscan_labels']

# Create a DataFrame for plotting
plot_data = pd.DataFrame({
    'Component_1': coordinates[:, 0],
    'Component_2': coordinates[:, 1],
    'Cluster': cluster_labels.astype(str)
})

# Create interactive scatter plot
import plotly.express as px

fig = px.scatter(
    plot_data,
    x='Component_1',
    y='Component_2',
    color='Cluster',
    title=f'{clustering_algorithm} Clustering using {visualization_method}',
    labels={
        'Component_1': x_label,
        'Component_2': y_label,
        'Cluster': 'Cluster'
    },
    opacity=0.65
)

fig.update_traces(
    marker=dict(size=5)
)

fig.update_layout(
    height=600,
    legend_title_text='Cluster'
)

# Display chart
st.plotly_chart(fig, use_container_width=True)
