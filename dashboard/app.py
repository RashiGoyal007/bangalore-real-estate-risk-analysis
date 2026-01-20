from pathlib import Path
import pandas as pd
import streamlit as st

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "processed" / "dashboard_data.csv"

st.set_page_config(
    page_title="Bangalore Real Estate Risk Dashboard",
    layout="wide"
)

@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH)

df = load_data()

st.title("Bangalore Real Estate Risk and Volatility Analysis")
st.caption("Locality-level pricing stability, risk classification, and market segmentation")

st.sidebar.header("Filter Options")
selected_location = st.sidebar.selectbox(
    "Select a locality",
    sorted(df["location"].unique())
)

row = df[df["location"] == selected_location].iloc[0]

c1, c2, c3, c4 = st.columns(4)
c1.metric("Mean Price per Sqft (INR)", f"{int(row['mean_price_per_sqft']):,}")
c2.metric("Volatility Index", f"{row['volatility_index']:.3f}")
c3.metric("Risk Category", row["risk_category"])
with c4:
    st.write("Market Segment")
    st.subheader(row["cluster_label"])


left, right = st.columns([2, 1])

with left:
    st.subheader("Locality Summary")
    st.markdown(f"""
    **Location:** {row['location']}  
    **Listings:** {int(row['listings'])}  
    **Average BHK:** {row['avg_bhk']:.2f}  
    **Risk Category:** {row['risk_category']}  
    **Market Segment:** {row['cluster_label']}
""")


with right:
    st.subheader("Volatility Comparison")

    comparison_df = (
        df.sort_values("volatility_index", ascending=False)
          .head(15)[["location", "volatility_index"]]
    )

    if row["location"] not in comparison_df["location"].values:
        comparison_df = pd.concat([
            comparison_df,
            pd.DataFrame({
                "location": [row["location"]],
                "volatility_index": [row["volatility_index"]]
            })
        ])

    comparison_df = comparison_df.set_index("location")
    st.bar_chart(comparison_df)


st.subheader("Locality-Level Risk Overview")
st.dataframe(
    df.sort_values("volatility_index", ascending=False),
    use_container_width=True,
    hide_index=True
)

