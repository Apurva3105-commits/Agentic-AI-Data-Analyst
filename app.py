import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

from agent import generate_pandas_code
from data_utils import validate_code
from supabase_client import (
    save_query,
    get_history
)

st.set_page_config(
    page_title="Agentic AI Data Analyst",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Agentic AI Data Analyst")

uploaded_file = st.file_uploader(
    "Upload CSV",
    type=["csv"]
)

if uploaded_file is not None:

    try:

        df = pd.read_csv(uploaded_file)

        st.success(
            "CSV uploaded successfully!"
        )

        st.subheader(
            "Dataset Overview"
        )

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Rows",
                df.shape[0]
            )

        with col2:
            st.metric(
                "Columns",
                df.shape[1]
            )

        st.subheader(
            "Dataset Preview"
        )

        st.dataframe(
            df.head()
        )

        with st.expander(
            "Dataset Statistics"
        ):
            try:
                st.dataframe(
                    df.describe()
                )
            except:
                pass

        question = st.text_input(
            "Ask a question"
        )

        if st.button("Analyze"):

            with st.spinner(
                "Analyzing..."
            ):

                generated_code = (
                    generate_pandas_code(
                        df,
                        question
                    )
                )

            # st.subheader(
            #     "Generated Code"
            # )

            # st.code(
            #     generated_code,
            #     language="python"
            # )

            if not validate_code(
                generated_code
            ):
                st.error(
                    "Unsafe code detected."
                )
                st.stop()

            try:

                safe_globals = {
                    "__builtins__": {
                        "len": len,
                        "sum": sum,
                        "min": min,
                        "max": max,
                        "round": round
                    }
                }

                safe_locals = {
                    "df": df,
                    "pd": pd
                }

                exec(
                    generated_code,
                    safe_globals,
                    safe_locals
                )

                result = safe_locals.get(
                    "result"
                )

                st.subheader(
                    "Analysis Result"
                )

                if isinstance(
                    result,
                    pd.DataFrame
                ):

                    st.dataframe(
                        result
                    )

                elif isinstance(
                    result,
                    pd.Series
                ):

                    st.dataframe(
                        result
                    )

                    if len(result) > 1:

                        st.subheader(
                            "Visualization"
                        )

                        fig, ax = plt.subplots(
                            figsize=(8, 4)
                        )

                        result.plot(
                            kind="bar",
                            ax=ax
                        )

                        plt.xticks(
                            rotation=45
                        )

                        st.pyplot(fig)

                else:

                    st.success(
                        f"Answer: {result}"
                    )

                save_query(
                    uploaded_file.name,
                    question,
                    result
                )

            except Exception as e:

                st.error(
                    f"Analysis Error: {str(e)}"
                )

        st.subheader(
            "Query History"
        )

        try:

            history = get_history()

            if history:

                history_df = pd.DataFrame(
                    history
                )

                st.dataframe(
                    history_df
                )

        except Exception as e:

            st.warning(
                f"History unavailable: {e}"
            )

    except Exception as e:

        st.error(
            f"File Error: {str(e)}"
        )