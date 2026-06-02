import os

from dotenv import load_dotenv
from supabase import create_client

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

supabase = create_client(
    SUPABASE_URL,
    SUPABASE_KEY
)


def save_query(
    dataset_name,
    question,
    answer
):

    data = {
        "dataset_name": dataset_name,
        "question": question,
        "answer": str(answer)
    }

    supabase.table(
        "query_history"
    ).insert(data).execute()


def get_history():

    response = (
        supabase.table("query_history")
        .select("*")
        .order(
            "created_at",
            desc=True
        )
        .limit(20)
        .execute()
    )

    return response.data