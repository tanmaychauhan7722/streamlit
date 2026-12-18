import streamlit as st
import pandas as pd

st.title("raj")

path = r"/Users/tanmaychauhan77222/Documents/python project/streamlit/requirements.csv"
df = pd.read_csv(path)

rows = st.number_input("Rows to preview", min_value=1, max_value=len(df), value=12)
query = st.text_input("Filter text (optional)")
var = st.selectbox("Select view", ["dataframe", "shape", "head", "describe", "null values"])

if st.button("check"):
    view_df = df
    if query:
        mask = df.apply(lambda r: r.astype(str).str.contains(query, case=False, na=False).any(), axis=1)
        view_df = df[mask]

    if var == "dataframe":
        st.dataframe(view_df)
    elif var == "shape":
        st.write(view_df.shape)
    elif var == "head":
        st.dataframe(view_df.head(int(rows)))
    elif var == "describe":
        st.dataframe(view_df.describe())
    elif var == "null values":
        st.dataframe(view_df.isnull().sum().rename("null_count"))