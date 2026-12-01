import streamlit as st
import pandas as pd
import requests

st.set_page_config(
    page_title="Steam Smart Buy",
    page_icon="🎮",
    layout="wide"
)

st.title("🎮 Steam Smart Buy")
st.write("Find highly rated games that fit your budget and favorite genre.")

@st.cache_data
def load_data():
    return pd.read_csv("steam_games.csv")

df = load_data()

def find_games(games, genre, budget):
    matches = games[
        (games["genres"].str.contains(
            genre, case=False, na=False, regex=False
        )) &
        (games["price"] <= budget) &
        (games["num_reviews_total"] >= 10000)
    ]

    return matches.sort_values(
        "pct_pos_total", ascending=False
    ).head(5)

def check_deals(game_name):
    url = "https://www.cheapshark.com/api/1.0/games"

    headers = {
        "User-Agent": "SteamSmartBuy/1.0 (student project)"
    }

    try:
        response = requests.get(
            url,
            params={"title": game_name},
            headers=headers,
            timeout=15
        )

        response.raise_for_status()

        exact = [
            game for game in response.json()
            if game["external"].lower() == game_name.lower()
        ]

        if exact:
            return min(
                float(game["cheapest"]) for game in exact
            )

    except (requests.RequestException, ValueError):
        pass

    return None

st.sidebar.header("Your Preferences")

genre = st.sidebar.selectbox(
    "Favorite Genre",
    ["Action", "Adventure", "RPG",
     "Strategy", "Simulation", "Indie"]
)

budget = st.sidebar.slider(
    "Maximum Budget ($)",
    min_value=0,
    max_value=100,
    value=20,
    step=5
)

if st.sidebar.button("Find My Games", type="primary"):

    matches = find_games(df, genre, budget)

    if matches.empty:
        st.warning("No matching games found.")

    else:
        results = []

        with st.spinner("Checking current game prices..."):

            for _, game in matches.iterrows():

                name = game["name"]
                price = float(game["price"])
                lowest = check_deals(name)

                if lowest is None:
                    savings = None
                    discount = None
                else:
                    savings = round(max(price - lowest, 0), 2)
                    discount = round(
                        savings / price * 100, 1
                    ) if price > 0 else 0

                results.append({
                    "Game": name,
                    "Dataset Price ($)": price,
                    "Current Deal ($)": lowest,
                    "Savings ($)": savings,
                    "Discount (%)": discount,
                    "Positive Reviews (%)": game["pct_pos_total"],
                    "Total Reviews": game["num_reviews_total"]
                })

        results = pd.DataFrame(results)

        results = results.sort_values(
            "Discount (%)",
            ascending=False
        )

        st.subheader("Your Recommended Games")

        st.dataframe(
            results,
            hide_index=True,
            use_container_width=True
        )

        st.success("Search complete!")

        st.caption(
            "Savings are estimated using dataset prices "
            "and current CheapShark listings."
        )

st.divider()
st.caption("Steam Smart Buy | MIST 4600 | University of Georgia")
