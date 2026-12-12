# Budget Nudge Agent

A Streamlit dashboard for exploring how each expense affects a monthly budget. Enter a budget in the sidebar, add a transaction and review the spending feedback.

## Run locally

From the repository root with Python installed, run

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requriments.txt
python -m streamlit run app.py
```

The dependency filename is spelled `requriments.txt` in this repository.

## Try a sample budget

Set a monthly budget of ₹10,000 and record ₹500 for groceries. Compare the dashboard before and after adding another expense. The interface uses Streamlit session state for its transaction table. Use fictional entries for a demo.
