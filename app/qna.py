"""Q&A storage. The page only talks to a store with all/add/answer.

LocalStore keeps questions in memory (shared by everyone on the same server)
and starts from fake sample data. It resets when the app restarts, so it is
for demos only. Set up Google Sheets for the real event (see README).
"""
import csv
import uuid

import streamlit as st

from app import ui

COLUMNS = ["id", "asked_at", "team", "topic", "question", "answer", "answered_by", "answered_at"]


class LocalStore:
    def __init__(self, rows: list[dict]):
        self.rows = rows

    def all(self) -> list[dict]:
        return list(self.rows)

    def add(self, row: dict) -> None:
        self.rows.append(row)

    def answer(self, qid: str, **fields) -> None:
        next(r for r in self.rows if r["id"] == qid).update(fields)


def new_question(team: str, topic: str, question: str) -> dict:
    stamp = ui.now_hkt().strftime("%Y-%m-%d %H:%M")
    return dict.fromkeys(COLUMNS, "") | {
        "id": uuid.uuid4().hex[:8], "asked_at": stamp, "team": team, "topic": topic, "question": question
    }


def secret(name: str):
    try:
        return st.secrets.get(name)
    except FileNotFoundError:
        return None


@st.cache_resource
def get_store():
    with open(ui.ROOT / "data" / "sample_questions.csv", newline="") as f:
        return LocalStore(list(csv.DictReader(f)))
