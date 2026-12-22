# NextGen AI Masterclass: student hub

Streamlit app for the NextGen AI Masterclass bootcamp (Hong Kong, 23 to 24 January 2027).
It walks students through the schedule, the 10 challenges, the materials for each session,
and a Q&A where students ask and mentors answer.

## Run it locally

Install [`uv`](https://docs.astral.sh/uv/), then:

```
uv sync
uv run streamlit run streamlit_app.py
```

With no secrets the app runs in demo mode: the Q&A uses fake sample questions kept in
memory, and the mentor desk passcode is `demo`.

## Edit the content

All event copy lives in `content/`, so most changes need no code:

| File | What it holds |
|---|---|
| `content/schedule.toml` | Both days: venue, hours and start times in HKT |
| `content/challenges.toml` | The 10 problem statements |
| `content/materials.toml` | Resources per session (leave `url = ""` until a link is ready) and exit checklists |
| `content/info.toml` | Before-you-arrive list, awards |

Design rules (colours, fonts, logos) follow the event's DESIGN.md; the theme is in
`.streamlit/config.toml` and `app/style.css`.

## Code layout

```
streamlit_app.py      entry point: theme, top navigation, footer
app/ui.py             shared helpers (content loader, HKT clock, labels)
app/qna.py            Q&A stores: in-memory demo or Google Sheets
app/views/*.py        one file per page
```

## Q&A on Google Sheets

For the real event, store questions in a Google Sheet so every mentor sees the same list.

1. In Google Cloud, create a project, enable the **Google Sheets API**, create a service
   account and download a JSON key for it.
2. Create a Google Sheet. In row 1 of the first tab write these headers:
   `id, asked_at, team, topic, question, answer, answered_by, answered_at`.
3. Share the sheet with the service account's `client_email` as **Editor**.
4. Copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` (local) or paste it
   into the app's **Settings > Secrets** on Streamlit Community Cloud. Fill in the sheet key,
   the key fields and a `mentor_passcode`.

The app reads the sheet at most every 10 seconds per server to stay under the API quota.
Mentors can also answer straight in the sheet (columns F to H).

Never commit `secrets.toml` or any real student data; `data/sample_questions.csv` is fake.

## Deploy

The `main` branch deploys to Streamlit Community Cloud at the `nextgen-ai-bootcamp`
subdomain. Work on a branch and merge to `main` when it is ready to go public.
