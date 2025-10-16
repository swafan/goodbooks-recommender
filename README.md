# Goodbooks Recommender

A Jupyter-based exploratory system for generating personalized book recommendations using your favorite titles, co-reading patterns, and network analysis.

## Project Overview

This project explores how co-reading data can be used to infer taste communities and generate meaningful book recommendations beyond traditional collaborative filtering.
It combines **graph theory**, **SQL-based filtering**, **similarity metrics**, and **network visualization** to surface both familiar and unexpected connections between books.

## Features

- Visualize your **book taste community** using **interactive network graphs**.
- Compute **seed-based similarity** using multiple metrics (*Jaccard*, *cosin*e, *PMI*).
- Perform **SQL-based filtering and joins** directly on the Goodbooks database for reproducibility and transparency.
- Identify **connector books** bridging taste communities.  
- Highlight **core, influential books** via **betweeness** and **eigenvector centrality**.  
- Aggregate recommendations across multiple methods.  
- Export recommendations to CSV/Parquet for further use.

## Usage

1. Install dependencies
   ```bash
   pip install pandas sqlalchemy networkx pyvis ipython pyarrow

2. Set up the database
    Below script builds a local `goodbooks.db` SQLite database from the Goodbooks-10k CSV files.
   ```bash
    python init_db.py

3. Run notebooks sequentially, beginning with `01_seed_analysis.ipynb`, proceeding through `03_aggregated_recs.ipynb`. Use sliders to explore thresholds, top-N selections, and k-hop depths.
    * `01_seed_analysis.ipynb` – Builds SQL queries for co-reading data, computes book-to-book similarity metrics (Jaccard, Cosine, PMI), and generates naive recommendations.
    * `02_network_exploration.ipynb` – Creates network graphs from SQL-derived co-occurrence data, visualizes seed neighborhoods, and computes connector and cluster-based recommendations.
    * `03_aggregated_recs.ipynb` – Expands the graph to *k-hop* neighborhoods, applies centrality measures (betweenness, eigenvector), and aggregates recommendations across all methods.

## Notes
- Notebooks mix **Python (pandas, networkx)** and **SQL** — especially in Notebook 1 for reproducible joins and metric computation.
- Network visualizations are **interactive**; sliders change results in real time.
- Centrality-based recommendations highlight books that are **structurally important** in your taste network.
- Parquet storage allows state persistence across notebooks.

## Repository Structure

```
📂 goodbooks-recommender/
├── data/                                    # Raw Goodbooks-10k dataset
├── images/                                  # Sample visualizations
├── utils/                                   # Helper functions
├── venv/                                    # Virtual environment
├── 01_data_preparation_and_similarity.ipynb # Initial book selection & similarity metrics
├── 02_network_exploration.ipynb           # Network visualization & exploration
├── 03_network_expansion.ipynb             # K-hop expansion & centrality analysis
├── init_db.py                             # Database setup
├── goodbooks.db                           # SQLite database
├── all_recommendations.*                  # Final outputs (CSV/Parquet)
└── README.md
```

## Example Outputs and Visualization

Below are screenshots from sample analyses.
Red nodes indicate seed books (the user’s favorites); other colors represent distinct taste communities.

Seed Network (No-Hop, Jaccard ≥ 0.03)
![Network Visualization](images/Sample_graph_nohop_jaccard.png)

Zoomed-In View — books clustering tightly indicate strong shared readerships.
![Network Visualization](images/Sample_graph_nohop_jaccard_zoomed.png)

Expanded 3-Hop Network (Cosine ≥ 0.05) — highlighting bridges and often surprising "connectedness" of even distinct genres of books.
![Network Visualization](images/Sample_graph_3hop_cosine.png)

Based on these graphs, we generate recommendation tables like the following:

| book | authors | n_methods | appears_in_methods |
|---|---|---|---|
| middlesex | Jeffrey Eugenides | 4 | [connector_books (jaccard ≥ 0.03, top 30, 1 hops), global_affinity (jaccard ≥ 0.03, top 30, 1 hops), eigenvector_centrality (cosine ≥ 0.05, top 15, 3 hops), cluster_recommendations (jaccard ≥ 0.03, top 30, 1 hops)] |
| labyrinths: selected stories and other writings | Jorge Luis Borges, Donald A. Yates, James E. Irby, André Maurois | 3 | [connector_books (jaccard ≥ 0.03, top 30, 1 hops), global_affinity (jaccard ≥ 0.03, top 30, 1 hops), cluster_recommendations (jaccard ≥ 0.03, top 30, 1 hops)] |
| lolita | Vladimir Nabokov, Craig Raine | 3 | [connector_books (jaccard ≥ 0.03, top 30, 1 hops), eigenvector_centrality (cosine ≥ 0.05, top 15, 3 hops), betweenness_centrality (cosine ≥ 0.05, top 15, 3 hops)] |

*(Full output available in Notebook 3)*

## Data Sources

This project uses the [Goodbooks-10k dataset](https://github.com/zygmuntz/goodbooks-10k) which includes:
- `books.csv` - Book metadata (10,000 books)
- `ratings.csv` - User ratings
- `book_tags.csv` - Book-tag associations
- `tags.csv` - Tag definitions
- `to_read.csv` - Users' to-read lists

## Packages Used

| Category | Library |
|---|---|
| Core | `os`, `shutil`, `sqlite3`, `pandas`, `sqlalchemy` |
| Graph Analysis | `networkx` |
| Visualization | `pyvis.network`, `IPython.display` |
| Export | `pyarrow` (for Parquet), `prettytable` (for tabular display) |

## Future Directions

- Add community detection (Louvain / Leiden algorithms).
- Incorporate sentiment and genre embeddings for hybrid recommendations.
- Deploy as an interactive Streamlit or Dash app.

## Acknowledgements

- [Goodbooks-10k dataset](https://github.com/zygmuntz/goodbooks-10k) by Zygmunt Zając
- NetworkX community for graph analysis tools
- Pyvis for interactive network visualizations