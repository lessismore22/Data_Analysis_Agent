# Add your utilities or helper functions to this file.

import os
from dotenv import load_dotenv, find_dotenv
                     
def load_env():
    _ = load_dotenv(find_dotenv(), override=True)

def get_openai_api_key():
    load_env()
    return os.getenv("GROQ_API_KEY")

def get_openai_base_url():
    return "https://api.groq.com/openai/v1"

def get_groq_api_key():
    load_env()
    groq_api_key = os.getenv("GROQ_API_KEY")
    return groq_api_key

import duckdb

def get_db_connection(file_path, table_name="sales"):
    """Create a DuckDB connection and register the Parquet dataset."""

    con = duckdb.connect()

    con.execute(
        f"CREATE VIEW {table_name} AS SELECT * FROM read_parquet('{file_path}')"
    )

    return con

def get_phoenix_endpoint():
    load_env()
    phoenix_endpoint = os.getenv("PHOENIX_COLLECTOR_ENDPOINT")
    return phoenix_endpoint


