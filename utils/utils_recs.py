# utils_recs.py
import os
import pandas as pd

# Global recommendations DataFrame
all_recommendations = pd.DataFrame(columns=[
    "book", "method", "metric", "threshold", "top_n", "hops", "measure"
])

def store_recommendations_parquet(
    df,
    method,
    metric,
    threshold,
    top_n,
    hops,
    measure_col,
    filename="all_recommendations.parquet"
):
    """
    Appends a recommendation result to a persistent parquet file.
    Automatically creates the file if it doesn't exist.
    """
    # --- Normalize column names ---
    df = df.rename(columns={c: c.lower() for c in df.columns})
    measure_col = measure_col.lower()
    if measure_col not in df.columns:
        raise ValueError(f"'{measure_col}' not found in DataFrame columns: {df.columns.tolist()}")

    # --- Build the new record(s) ---
    temp = pd.DataFrame({
        "book": df["book"],
        "method": method,
        "metric": metric,
        "threshold": threshold,
        "top_n": top_n,
        "hops": hops,
        "measure": df[measure_col]
    })

    # --- Load or initialize ---
    if os.path.exists(filename):
        all_recs = pd.read_parquet(filename)
    else:
        all_recs = pd.DataFrame(columns=temp.columns)

    # --- Concatenate and save ---
    all_recs = pd.concat([all_recs, temp], ignore_index=True)
    all_recs.to_parquet(filename, index=False)

    return all_recs
