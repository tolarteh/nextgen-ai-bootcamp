"""Q&A storage. The page only talks to a store with all/add/answer.

SheetsStore is used when [qna_sheet] is in secrets (see README). Otherwise
LocalStore keeps questions in memory, shared by everyone on the server and
seeded with fake sample data; it resets on restart, so it is for demos only.
"""
import csv
import time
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


class SheetsStore:
    """Rows live in the first worksheet of a Google Sheet; row 1 holds COLUMNS."""

    def __init__(self, cfg):
        import gspread

        client = gspread.service_account_from_dict(dict(cfg["service_account"]))
        self.ws = client.open_by_key(cfg["sheet_key"]).sheet1
        self._rows, self._read_at = [], 0.0

    def all(self) -> list[dict]:
        if time.time() - self._read_at > 10:  # stay well under the Sheets read quota
            self._rows = [{k: str(v) for k, v in r.items()} for r in self.ws.get_all_records()]
            self._read_at = time.time()
        return self._rows

    def add(self, row: dict) -> None:
        self.ws.append_row([row[c] for c in COLUMNS])
        self._read_at = 0

    def answer(self, qid: str, **fields) -> None:
        r = self.ws.find(qid, in_column=1).row
        self.ws.update([[fields["answer"], fields["answered_by"], fields["answered_at"]]], f"F{r}:H{r}")
        self._read_at = 0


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
    if cfg := secret("qna_sheet"):
        return SheetsStore(cfg)
    with open(ui.ROOT / "data" / "sample_questions.csv", newline="") as f:
        return LocalStore(list(csv.DictReader(f)))
