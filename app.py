# Recruiter Leaderboard Streamlit App (auto-generated)
import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="Recruiter Leaderboard", layout="wide")

# ---------- USER CONFIG ----------
# Replace this URL with your Google Sheets "Publish to web" CSV URL
CSV_URL = st.secrets.get("CSV_URL", "https://docs.google.com/spreadsheets/d/e/YOUR_ID/pub?gid=0&single=true&output=csv")
REFRESH_SECONDS = 30  # cache TTL (seconds)
# ---------------------------------

@st.cache_data(ttl=REFRESH_SECONDS)
def load_data(url):
    df = pd.read_csv(url)
    return df

st.title("🏆 Recruiter Leaderboard — Live")

try:
    df = load_data(CSV_URL)
except Exception as e:
    st.error(f"Couldn't load data from CSV_URL. Check the URL or network. Error: {e}")
    st.stop()

# Show detected columns
with st.expander("Columns detected (from your sheet)"):
    st.write(df.columns.tolist())

# Sidebar controls
st.sidebar.header("Controls")
search = st.sidebar.text_input("Search (name / any field contains)", "")
group_by_col = st.sidebar.selectbox("Group / Team column (optional)", [None] + df.columns.tolist(), index=0)
metric_col = st.sidebar.selectbox("Metric to rank by", df.columns.tolist(), index=0)
ascending = st.sidebar.checkbox("Ascending order (low→high)", value=False)
top_n = st.sidebar.number_input("Top N rows (0 = all)", min_value=0, value=20, step=5)

# Filtering by search
if search:
    df = df[df.apply(lambda row: row.astype(str).str.contains(search, case=False).any(), axis=1)]

# Parse metric column to numeric
def parse_metric_col(series):
    try:
        # remove percent signs and commas
        s = series.astype(str).str.replace("%", "").str.replace(",", "").str.strip()
        return pd.to_numeric(s, errors="coerce").fillna(0)
    except Exception:
        return pd.Series([0]*len(series))

df["_metric_val"] = parse_metric_col(df[metric_col])
df["_rank"] = df["_metric_val"].rank(method="min", ascending=ascending).astype(int)
df = df.sort_values(by=["_metric_val"], ascending=ascending, ignore_index=True)

if top_n > 0:
    df_display = df.head(int(top_n)).copy()
else:
    df_display = df.copy()

st.subheader("Leaderboard")
# Header columns
cols_layout = st.columns([1, 4, 2, 2, 2])
cols_layout[0].markdown("**Rank**")
cols_layout[1].markdown("**Recruiter / Primary field**")
cols_layout[2].markdown(f"**{metric_col}**")
cols_layout[3].markdown("**Metric (numeric)**")
cols_layout[4].markdown("**Details**")

for i, row in df_display.iterrows():
    rank = row["_rank"]
    # heuristics to pick a name field
    name = None
    for candidate in ['Recruiter','Name','Recruiter Name','Recruiter_Name'] + list(df.columns):
        if candidate in row.index and pd.notna(row[candidate]):
            name = row[candidate]
            break
    if name is None:
        name = str(row.name)
    raw_val = row.get(metric_col, "")
    metric_val = row["_metric_val"]
    team = row.get(group_by_col) if group_by_col else None

    if rank == 1:
        rank_badge = f"🥇 {rank}"
    elif rank == 2:
        rank_badge = f"🥈 {rank}"
    elif rank == 3:
        rank_badge = f"🥉 {rank}"
    else:
        rank_badge = f"{rank}"

    c0, c1, c2, c3, c4 = st.columns([0.6, 3.5, 1.6, 1.2, 2.0])
    with c0:
        st.markdown(f"**{rank_badge}**")
    with c1:
        st.markdown(f"**{name}**")
        if team:
            st.caption(f"Team: {team}")
    with c2:
        st.metric(label=metric_col, value=str(raw_val))
    with c3:
        st.write(round(metric_val, 2))
    with c4:
        st.write(row.to_dict())

st.markdown("---")
col_dl, col_refresh, col_last = st.columns([1,1,2])
with col_dl:
    csv = df.to_csv(index=False)
    st.download_button("Download current CSV", data=csv, file_name=f"leaderboard_{datetime.utcnow().strftime('%Y%m%dT%H%M%SZ')}.csv")
with col_refresh:
    if st.button("Force refresh now"):
        st.experimental_memo.clear()
        st.experimental_rerun()
with col_last:
    st.write(f"Last refresh: {datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S')} UTC")

st.caption(f"This dashboard auto-refreshes every {REFRESH_SECONDS} seconds (cache TTL). Use 'Force refresh now' for immediate update.")

st.markdown("---")
st.markdown("Built with Streamlit — live from your Google Sheet.")
