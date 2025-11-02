

import streamlit as st
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

st.set_page_config(page_title="AI Data Analyzer", layout="wide")

st.markdown("""
    <style>
        body {
            background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
            font-family: 'Poppins', sans-serif;
        }
        .main-title {
            font-size: 60px;
            color: white;
            text-align: center;
            font-weight: 800;
            letter-spacing: 1px;
            padding-top: 10px;
            padding-bottom: 5px;
        }
        .tagline {
            text-align: center;
            color: white;
            font-size: 22px;
            margin-bottom: 25px;
        }
        .card {
            background: grey;
            backdrop-filter: blur(15px);
            padding: 25px;
            border-radius: 18px;
            border: 1px solid rgba(255, 255, 255, 0.15);
            box-shadow: 0px 4px 25px rgba(0, 0, 0, 0.4);
            margin-bottom: 20px;
        }
        .section-title {
            font-size: 25px;
            font-weight: 700;
            color: white    ;
            padding-bottom: 10px;
        }
        .stButton > button {
            background: linear-gradient(90deg, #00C9FF, #92FE9D);
            color: black;
            border-radius: 10px;
            font-weight: 600;
            padding: 8px 20px;
            border: none;
        }
        .stButton > button:hover {
            transform: scale(1.05);
            background: linear-gradient(90deg, #92FE9D, #00C9FF);
        }
        .sidebar .sidebar-content {
            background: #101820 !important;
        }
        .css-18e3th9 {
            padding-top: 0rem;
        }
        h3, h4, h5, h6, label, p {
            color: white !important;
        }
        .metric-box {
            background: grey;
            border-radius: 10px;
            padding: 15px;
            text-align: center;
            color: black;
            font-weight: 600;
        }
        .st-emotion-cache-6px8kg.e4man1110 {
          background: black;
        }
        header.stAppHeader.st-emotion-cache-gquqoo.e3g0k5y1 {
            background: black;
        }
        
        /* NAV BAR BUTTONS STYLING */
        .nav-button {
            width: 100%;
            margin: 8px 0;
            font-size: 20px !important;
            padding: 12px 20px !important;
        }
        .nav-button-active {
            background: linear-gradient(90deg, #00C9FF, #92FE9D) !important;
            color: black !important;
            font-weight: 700 !important;
        }
        .nav-button-inactive {
            background: rgba(255, 255, 255, 0.1) !important;
            color: white !important;
            border: 1px solid rgba(255, 255, 255, 0.2) !important;
        }
        
        /* SIDEBAR MENU LABEL SIZE INCREASED */
        .st-emotion-cache-16idsys p {
            font-size: 26px !important;
            font-weight: 700;
        }

        .st-emotion-cache-mdg660.et2rgd20 {
           font-size: 50px;
           text-align: center;
        }
    </style>
""", unsafe_allow_html=True)

st.markdown("<div class='main-title'>Data Analysis Dashboard</div>", unsafe_allow_html=True)

st.sidebar.markdown("Menu")

if "df" not in st.session_state:
    st.session_state.df = None

if "current_page" not in st.session_state:
    st.session_state.current_page = "Upload Data"

menu_options = ["Upload Data", "Summary", "Visualization", "Missing Data", "Export"]

for option in menu_options:
    if st.sidebar.button(option, key=option, 
                        use_container_width=True,
                        type="primary" if st.session_state.current_page == option else "secondary"):
        st.session_state.current_page = option

if st.session_state.current_page == "Upload Data":
    st.markdown("<div class='section-title'>Upload Your Dataset</div>", unsafe_allow_html=True)

    uploaded_file = st.file_uploader("Choose a CSV file", type=["csv"])
    if uploaded_file:
        try:
            st.session_state.df = pd.read_csv(uploaded_file)
            df = st.session_state.df
            st.success("File uploaded successfully!")

            st.dataframe(df.head(10), use_container_width=True)

            col1, col2, col3 = st.columns(3)
            col1.markdown(f"<div class='metric-box'>Rows<br>{df.shape[0]}</div>", unsafe_allow_html=True)
            col2.markdown(f"<div class='metric-box'>Columns<br>{df.shape[1]}</div>", unsafe_allow_html=True)
            col3.markdown(f"<div class='metric-box'>Missing Values<br>{df.isnull().sum().sum()}</div>", unsafe_allow_html=True)

            with st.expander("Data Types"):
                st.write(df.dtypes)
        except Exception as e:
            st.error(f"Failed to load: {e}")
    else:
        st.info("Upload a CSV file to get started.")
    st.markdown("</div>", unsafe_allow_html=True)

elif st.session_state.current_page == "Summary":
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.markdown("<div class='section-title'>Data Summary</div>", unsafe_allow_html=True)
    
    if st.session_state.df is not None:
        df = st.session_state.df
        st.dataframe(df.describe(), use_container_width=True)

        mean_val = round(df.mean(numeric_only=True).mean(), 2)
        med_val = round(df.median(numeric_only=True).mean(), 2)
        std_val = round(df.std(numeric_only=True).mean(), 2)

        col1, col2, col3 = st.columns(3)
        col1.markdown(f"<div class='metric-box'>Average Mean<br>{mean_val}</div>", unsafe_allow_html=True)
        col2.markdown(f"<div class='metric-box'>Median Value<br>{med_val}</div>", unsafe_allow_html=True)
        col3.markdown(f"<div class='metric-box'>Std Dev<br>{std_val}</div>", unsafe_allow_html=True)
    else:
        st.warning("Please upload data first.")
    st.markdown("</div>", unsafe_allow_html=True)

elif st.session_state.current_page == "Visualization":
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.markdown("<div class='section-title'>Visual Insights</div>", unsafe_allow_html=True)
    
    if st.session_state.df is not None:
        df = st.session_state.df
        plot_type = st.selectbox("Select Plot Type", ["Histogram", "Bar Chart", "Box Plot", "Scatter Plot", "Heatmap", "Pairplot"])

        if plot_type == "Histogram":
            col = st.selectbox("Select Numeric Column", df.select_dtypes(include=np.number).columns)
            fig, ax = plt.subplots()
            sns.histplot(df[col], kde=True, color="#00E6FF", ax=ax)
            st.pyplot(fig)

        elif plot_type == "Bar Chart":
            col = st.selectbox("Select Categorical Column", df.select_dtypes(include='object').columns)
            fig, ax = plt.subplots()
            df[col].value_counts().plot(kind="bar", color="#92FE9D", ax=ax)
            st.pyplot(fig)

        elif plot_type == "Box Plot":
            col = st.selectbox("Select Numeric Column", df.select_dtypes(include=np.number).columns)
            fig, ax = plt.subplots()
            sns.boxplot(y=df[col], color="#00C9FF", ax=ax)
            st.pyplot(fig)

        elif plot_type == "Scatter Plot":
            x = st.selectbox("X Axis", df.columns)
            y = st.selectbox("Y Axis", df.columns)
            fig, ax = plt.subplots()
            sns.scatterplot(x=df[x], y=df[y], color="#FFD700", ax=ax)
            st.pyplot(fig)

        elif plot_type == "Heatmap":
            numeric_df = df.select_dtypes(include=[np.number])

            if numeric_df.shape[1] == 0:
                st.warning("⚠️ No numeric columns found for correlation heatmap.")
            else:
                fig, ax = plt.subplots(figsize=(10, 6))
                sns.heatmap(numeric_df.corr(), annot=True, cmap="coolwarm", ax=ax)
                ax.set_title("Correlation Heatmap", color="white")
                st.pyplot(fig)


        elif plot_type == "Pairplot":
            st.info("Generating pairplot...")
            fig = sns.pairplot(df.select_dtypes(include=np.number))
            st.pyplot(fig)
    else:
        st.warning("Upload dataset first.")
    st.markdown("</div>", unsafe_allow_html=True)

elif st.session_state.current_page == "Missing Data":
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.markdown("<div class='section-title'>Handle Missing Values</div>", unsafe_allow_html=True)

    if st.session_state.df is not None:
        df = st.session_state.df.copy()
        st.write("Missing Values per Column:")
        st.dataframe(df.isnull().sum())

        action = st.radio("Choose Action", ["None", "Drop Missing Rows", "Fill with Mean"], horizontal=True)
        if action == "Drop Missing Rows":
            df = df.dropna()
            st.session_state.df = df
            st.success("Missing rows removed successfully!")
        elif action == "Fill with Mean":
            df = df.fillna(df.mean(numeric_only=True))
            st.session_state.df = df
            st.success("Missing values replaced with mean.")
    else:
        st.warning("Upload dataset first.")
    st.markdown("</div>", unsafe_allow_html=True)

elif st.session_state.current_page == "Export":
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.markdown("<div class='section-title'>Export Summary Report</div>", unsafe_allow_html=True)

    if st.session_state.df is not None:
        summary = st.session_state.df.describe()
        csv = summary.to_csv().encode('utf-8')
        st.download_button("Download CSV Report", csv, "data_summary.csv")
    else:
        st.warning("Upload dataset first.")
    st.markdown("</div>", unsafe_allow_html=True)