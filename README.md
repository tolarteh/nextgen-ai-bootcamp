# NextGen AI Masterclass: student hub

Streamlit app for the NextGen AI Masterclass bootcamp (Hong Kong, 23 to 24 January 2027).
It follows the student's journey: Home, Before You Arrive, Day 1, Day 2, and Resources & Help.
Cards on those pages open the AI Innovation Challenge and a Q&A where students ask and mentors answer.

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
| `content/info.toml` | Welcome, before-you-arrive checklists, travel reminder, learning outcomes |
| `content/schedule.toml` | Both days: venue, hours and start times in HKT |
| `content/materials.toml` | Speaker, objective, resources, takeaways and exit checklist per session (leave `url = ""` until a link is ready) |
| `content/challenges.toml` | The 10 problem statements |
| `content/pitch.toml` | Judging criteria, submission steps, awards and pitch toolkit |
| `content/tools.toml` | AI tools and their restrictions in Hong Kong, with sources and the date checked |
| `content/help.toml` | FAQ, quick fixes and organiser contact |

### Clear a "to be confirmed" marker

| Detail | Change |
|---|---|
| Venue and hours of a day | `venue_confirmed = true` in `schedule.toml` |
| Criteria weights | `criteria_tbc = ""` in `pitch.toml` |
| Deck deadline, pitch duration | Write it in `detail` and set `tbc = ""` on that step in `pitch.toml` |
| Organiser contact | `contact = "..."` in `help.toml` |
| Speaker of a session | `speaker = "..."` in `materials.toml` |

Design rules (colours, fonts, logos) follow the event's DESIGN.md; the theme is in
`.streamlit/config.toml` and `app/style.css`.

## Code layout

```
streamlit_app.py      entry point: menu, theme, footer
app/ui.py             shared helpers (content loader, HKT clock, labels)
app/day.py            what Day 1 and Day 2 share: venue, sessions, schedule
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

After merging changes to Python files, open **Manage app > Reboot app**: a running server can
keep the old modules in memory and show errors. Edits to `content/` alone do not need it.
