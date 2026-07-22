import streamlit as st
import pandas as pd
import plotly.express as px

from src.predictor import (
    find_title_cluster,
    recommend_content
)
import streamlit as st
import pandas as pd
import plotly.express as px

from src.predictor import (
    find_title_cluster,
    recommend_content
)

from src.dashboard_analysis import (
    get_content_statistics,
    get_top_genres,
    get_top_countries,
    get_year_analysis,
    get_cluster_summary
)


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Netflix Content Segmentation",
    page_icon="🎬",
    layout="wide"
)


# ==========================================
# LOAD CSS
# ==========================================

with open("assets/style.css") as f:

    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )


# ==========================================
# LOAD DATA
# ==========================================

@st.cache_data
def load_data():

    df = pd.read_csv(
        "data/netflix_clustered.csv"
    )

    return df



df = load_data()



# ==========================================
# HEADER
# ==========================================

st.markdown(
    """
    <div class="main-title">
    🎬 Netflix Content Segmentation
    </div>

    <div class="subtitle">
    AI-powered Netflix Content Clustering using Machine Learning
    </div>
    """,
    unsafe_allow_html=True
)


st.write("")



# ==========================================
# DASHBOARD METRICS
# ==========================================

col1, col2, col3 = st.columns(3)


with col1:

    st.markdown(
        f"""
        <div class="card">

        <h3>Total Titles</h3>

        <div class="metric">
        {len(df)}
        </div>

        </div>
        """,
        unsafe_allow_html=True
    )


with col2:

    st.markdown(
        f"""
        <div class="card">

        <h3>Total Clusters</h3>

        <div class="metric">
        {df['cluster'].nunique()}
        </div>

        </div>
        """,
        unsafe_allow_html=True
    )


with col3:

    largest_cluster = (
        df["cluster"]
        .value_counts()
        .idxmax()
    )


    st.markdown(
        f"""
        <div class="card">

        <h3>Largest Cluster</h3>

        <div class="metric">
        {largest_cluster}
        </div>

        </div>
        """,
        unsafe_allow_html=True
    )



# ==========================================
# CLUSTER DISTRIBUTION
# ==========================================


st.subheader(
    "📊 Netflix Content Clusters"
)



cluster_count = (
    df["cluster"]
    .value_counts()
    .reset_index()
)


cluster_count.columns = [
    "Cluster",
    "Count"
]



fig = px.pie(
    cluster_count,
    names="Cluster",
    values="Count",
    title="Content Distribution Across Clusters"
)


st.plotly_chart(
    fig,
    width="stretch"
)



# ==========================================
# SEARCH CONTENT
# ==========================================


st.subheader(
    "🔍 Search Netflix Title"
)



title = st.text_input(
    "Enter Movie or TV Show Name"
)



if title:


    movie = find_title_cluster(
        df,
        title
    )


    if movie is not None:


        st.success(
            "Title Found Successfully"
        )


        st.write(
            "### 🎬 Selected Content"
        )


        c1,c2,c3 = st.columns(3)



        with c1:

            st.metric(
                "Title",
                movie["title"]
            )


        with c2:

            st.metric(
                "Cluster",
                movie["cluster"]
            )


        with c3:

            st.metric(
                "Release Year",
                movie["release_year"]
            )


        st.write(
            "**Genre:**",
            movie["listed_in"]
        )


        st.write("---")


        # Recommendations


        st.subheader(
            "🎯 Similar Content"
        )


        recommendations = recommend_content(
            df,
            movie["cluster"],
            movie["title"]
        )


        st.dataframe(
            recommendations,
            width="stretch"
        )



    else:


        st.warning(
            "Title not found in Netflix dataset"
        )



# ==========================================
# CLUSTER EXPLORER
# ==========================================


st.subheader(
    "🎯 Explore Netflix Segments"
)



selected_cluster = st.selectbox(
    "Choose Cluster",
    sorted(
        df["cluster"].unique()
    )
)



cluster_data = df[
    df["cluster"] == selected_cluster
]



st.info(
    f"Cluster {selected_cluster} contains {len(cluster_data)} titles"
)



st.dataframe(
    cluster_data[
        [
            "title",
            "type",
            "release_year",
            "rating",
            "listed_in"
        ]
    ].head(30),
    width="stretch"
)

# ==========================================
# ADVANCED ANALYTICS
# ==========================================

st.markdown("---")

st.header(
    "📈 Netflix Advanced Analytics"
)


# --------------------------
# Content Type Analysis
# --------------------------

st.subheader(
    "🎬 Movies vs TV Shows"
)


content_stats = get_content_statistics(df)


fig_type = px.bar(
    content_stats,
    x="Type",
    y="Count",
    text="Count",
    title="Content Type Distribution"
)


st.plotly_chart(
    fig_type,
    width="stretch"
)



# --------------------------
# Top Genres
# --------------------------

st.subheader(
    "🎭 Top Netflix Genres"
)


genres = get_top_genres(
    df,
    10
)


fig_genre = px.bar(
    genres,
    x="Count",
    y="Genre",
    orientation="h",
    title="Most Popular Genres"
)


st.plotly_chart(
    fig_genre,
    width="stretch"
)



# --------------------------
# Countries
# --------------------------

st.subheader(
    "🌍 Top Producing Countries"
)


countries = get_top_countries(
    df,
    10
)


fig_country = px.bar(
    countries,
    x="Count",
    y="Country",
    orientation="h",
    title="Top Netflix Countries"
)


st.plotly_chart(
    fig_country,
    width="stretch"
)



# --------------------------
# Release Trend
# --------------------------

st.subheader(
    "📅 Netflix Content Growth"
)


years = get_year_analysis(df)


fig_year = px.line(
    years,
    x="Year",
    y="Count",
    title="Content Added By Release Year"
)


st.plotly_chart(
    fig_year,
    width="stretch"
)



# --------------------------
# Cluster Summary
# --------------------------

st.subheader(
    "🎯 Cluster Intelligence"
)


cluster_summary = get_cluster_summary(df)


st.dataframe(
    cluster_summary,
    width="stretch"
)

# ==========================================
# FOOTER
# ==========================================

st.markdown(
    """
    ---
    Built with ❤️ using Python, Machine Learning,
    K-Means Clustering and Streamlit
    """
)