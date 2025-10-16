# init_db.py
from sqlalchemy import create_engine, Table, Column, Integer, String, Float, MetaData, text

engine = create_engine("sqlite:///goodbooks.db")
metadata = MetaData()

# If any old tables exist, drop them first (safe while developing)
with engine.begin() as conn:
    conn.execute(text("DROP TABLE IF EXISTS ratings"))
    conn.execute(text("DROP TABLE IF EXISTS books"))
    conn.execute(text("DROP TABLE IF EXISTS authors"))

# Define tables (fresh)
books = Table(
    "books", metadata,
    Column("id", Integer, primary_key=True, autoincrement=True),
    Column("title", String),
    Column("author_id", Integer),
    Column("avg_rating", Float),
)

authors = Table(
    "authors", metadata,
    Column("id", Integer, primary_key=True, autoincrement=True),
    Column("name", String)
)

ratings = Table(
    "ratings", metadata,
    Column("id", Integer, primary_key=True, autoincrement=True),
    Column("book_id", Integer),
    Column("user_id", Integer),
    Column("rating", Integer)
)

# Create tables (now they will be created because we dropped old ones)
metadata.create_all(engine)

# Insert sample data - you can omit 'id' because autoincrement handles it
with engine.begin() as conn:
    conn.execute(authors.insert(), [
        {"name": "Maggie Nelson"},
        {"name": "Italo Calvino"}
    ])
    conn.execute(books.insert(), [
        {"title": "The Argonauts", "author_id": 1, "avg_rating": 4.2},
        {"title": "Invisible Cities", "author_id": 2, "avg_rating": 4.3}
    ])
    conn.execute(ratings.insert(), [
        {"book_id": 1, "user_id": 101, "rating": 5},
        {"book_id": 1, "user_id": 102, "rating": 4},
        {"book_id": 2, "user_id": 101, "rating": 5},
    ])

print("Database initialized: goodbooks.db")
