
import streamlit as st
import pandas as pd
import plotly.express as px

from datadoctor.core.pipeline import analyze_dataset



# ----------------------------------
# PAGE CONFIGURATION
# ----------------------------------

st.set_page_config(
    page_title="DataDoctor AI",
    page_icon="🩺",
    layout="wide",
)

# ----------------------------------
# CUSTOM CSS
# ----------------------------------

st.markdown(
    """
    <style>
    .main {
        background-color: #f8fafc;
    }

    .block-container {
        padding-top: 2rem;
    }

    </style>
    """,
    unsafe_allow_html=True,
)

# ----------------------------------
# HEADER
# ----------------------------------

st.title("🩺 DataDoctor AI")
st.success("TEST: YOU ARE RUNNING THE UPDATED APP.PY")
st.subheader("Intelligent Dataset Health & Quality Analyzer")

st.write(
    "Upload your CSV dataset and let DataDoctor AI "
    "analyze its quality, detect issues, and generate recommendations."
)

st.divider()

# ----------------------------------
# SIDEBAR
# ----------------------------------

st.sidebar.title("⚙️ Settings")

correlation_method = st.sidebar.selectbox(
    "Correlation Method",
    ["pearson", "spearman"],
)

correlation_threshold = st.sidebar.slider(
    "Correlation Threshold",
    min_value=0.50,
    max_value=1.00,
    value=0.80,
    step=0.05,
)

# ----------------------------------
# FILE UPLOAD
# ----------------------------------

uploaded_file = st.file_uploader(
    "Upload your CSV dataset",
    type=["csv"],
)

if uploaded_file is not None:

    try:
        df = pd.read_csv(uploaded_file)

        if df.empty:
            st.warning("The uploaded CSV contains no data.")
            st.stop()

        st.success("Dataset uploaded successfully!")

        # ----------------------------------
        # ANALYZE DATASET
        # ----------------------------------

        with st.spinner("DataDoctor AI is analyzing your dataset..."):

            report = analyze_dataset(
                df,
                correlation_method=correlation_method,
                correlation_threshold=correlation_threshold,
            )

        st.success("Dataset analysis completed!")

        # ----------------------------------
        # DATASET OVERVIEW
        # ----------------------------------

        st.header("📊 Dataset Overview")

        profile = report["dataset_profile"]["dataset_overview"]

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Total Rows", profile["total_rows"])
        col2.metric("Total Columns", profile["total_columns"])
        col3.metric("Duplicate Rows", profile["duplicate_rows"])

        memory_mb = profile["memory_usage_bytes"] / (1024 * 1024)

        col4.metric("Memory Usage", f"{memory_mb:.2f} MB")

        # ----------------------------------
        # QUALITY SCORE
        # ----------------------------------

        st.divider()
        st.header("🩺 Dataset Health Score")

        quality = report["quality_score"]

        score = quality["overall_score"]
        label = quality["quality_label"]

        score_col1, score_col2 = st.columns(2)

        score_col1.metric(
            "Overall Quality Score",
            f"{score:.2f}/100",
        )

        score_col2.metric(
            "Quality Status",
            label,
        )

        st.progress(int(max(0, min(100, score))))

        st.caption(quality["scoring_note"])

        # ----------------------------------
        # COMPONENT SCORES
        # ----------------------------------

        st.subheader("Quality Component Scores")

        component_scores = quality["component_scores"]

        component_df = pd.DataFrame(
            {
                "Component": list(component_scores.keys()),
                "Score": list(component_scores.values()),
            }
        )

        fig = px.bar(
            component_df,
            x="Component",
            y="Score",
            range_y=[0, 100],
            title="Dataset Quality by Component",
            text_auto=".2f",
        )

        st.plotly_chart(fig, use_container_width=True)

        # ----------------------------------
        # MISSING VALUES
        # ----------------------------------

        st.divider()
        st.header("🔍 Missing Value Analysis")

        missing = report["missing_values"]

        st.metric(
            "Total Missing Values",
            missing["total_missing_values"],
        )

        missing_df = pd.DataFrame(
            missing["column_analysis"]
        )

        if not missing_df.empty:
            missing_df = missing_df[
                missing_df["missing_count"] > 0
            ]

            if not missing_df.empty:

                st.dataframe(
                    missing_df,
                    use_container_width=True,
                )

                fig = px.bar(
                    missing_df,
                    x="column_name",
                    y="missing_percentage",
                    title="Missing Values by Column (%)",
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True,
                )
            else:
                st.success("No missing values detected.")

        # ----------------------------------
        # DUPLICATES
        # ----------------------------------

        st.divider()
        st.header("📑 Duplicate Analysis")

        duplicate = report["duplicates"]

        dup_col1, dup_col2 = st.columns(2)

        dup_col1.metric(
            "Duplicate Rows",
            duplicate["duplicate_count"],
        )

        dup_col2.metric(
            "Duplicate Percentage",
            f'{duplicate["duplicate_percentage"]:.2f}%',
        )

    
        # ----------------------------------
        # OUTLIERS
        # ----------------------------------

        st.divider()
        st.header("📈 Outlier Analysis")

        outliers = report["outliers"]

        outlier_df = pd.DataFrame(
            outliers["column_analysis"]
        )

        if not outlier_df.empty:

            st.dataframe(
                outlier_df,
                use_container_width=True,
            )

            fig = px.bar(
                outlier_df,
                x="column_name",
                y="outlier_count",
                title="Potential Outliers by Column",
            )

            st.plotly_chart(
                fig,
                use_container_width=True,
            )

        else:
            st.info("No numeric columns available for outlier analysis.")


        # ----------------------------------
        # CORRELATION
        # ----------------------------------

        st.divider()
        st.header("🔗 Correlation Analysis")

        correlation = report["correlation"]
        correlation_matrix = correlation["correlation_matrix"]

        if correlation_matrix:

            correlation_df = pd.DataFrame(
                correlation_matrix
            )

            fig = px.imshow(
                correlation_df,
                text_auto=".2f",
                aspect="auto",
                color_continuous_scale="RdBu_r",
                zmin=-1,
                zmax=1,
                title="Feature Correlation Heatmap",
            )

            st.plotly_chart(
                fig,
                use_container_width=True,
            )
        else:
            st.info("Not enough numeric columns for correlation analysis.")

       
        # ----------------------------------
        # RECOMMENDATIONS
        # ----------------------------------

        st.divider()
        st.header("💡 AI Recommendations")

        recommendation_report = report["recommendations"]

        recommendations = recommendation_report["recommendations"]

        summary = recommendation_report["priority_summary"]

        rec_col1, rec_col2, rec_col3 = st.columns(3)

        rec_col1.metric("High Priority", summary["high"])
        rec_col2.metric("Medium Priority", summary["medium"])
        rec_col3.metric("Low Priority", summary["low"])

        if recommendations:

            for item in recommendations:

                priority = item["priority"].upper()

                with st.expander(
                    f'{priority} PRIORITY — {item["title"]}'
                ):
                    st.write(f'**Category:** {item["category"]}')
                    st.write(item["description"])
                    st.info(
                        f'Recommended Action: {item["recommended_action"]}'
                    )

        else:
            st.success("No recommendations. Your dataset looks healthy!")

        # ----------------------------------
        # COLUMN PROFILES
        # ----------------------------------

        st.divider()
        st.header("📋 Column Profiles")

        column_profiles = report["dataset_profile"]["column_profiles"]

        st.dataframe(
            pd.DataFrame(column_profiles),
            use_container_width=True,
        )

        # ----------------------------------
        # RAW DATA
        # ----------------------------------

        st.divider()
        st.header("👀 Dataset Preview")

        st.dataframe(
            df.head(20),
            use_container_width=True,
        )
        st.success("CHECKPOINT: DATASET PREVIEW COMPLETED!")

        # ----------------------------------
        # DOWNLOAD REPORT
        # ----------------------------------

        st.divider()
        st.success("TEST 2: DOWNLOAD SECTION REACHED!")
        st.header("📥 Download Analysis")

        report_json = pd.Series(report).to_json(
            indent=4,
            force_ascii=False,
            default_handler=str,
        )

        st.success("DOWNLOAD SECTION IS RUNNING!")

        st.download_button(
            label="📥 Download Analysis Report (JSON)",
            data=report_json,
            file_name="datadoctor_analysis.json",
            mime="application/json",
        )

    except Exception as error:
        st.error("DataDoctor AI encountered an error:")
        st.exception(error)
else:
    st.info("👆 Upload a CSV file to begin your dataset health check.")
