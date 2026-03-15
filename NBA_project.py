import streamlit as st
import pandas as pd
import numpy as np
import os
import requests
import io


csv_path = "NBA player stats 24-25.csv"

if not os.path.exists(csv_path):
    st.error(f"CSV file not found at: {csv_path}")
    st.stop()

df = pd.read_csv(csv_path)
df.columns = df.columns.str.strip()  # Clean column names


def generate_player_id(player_name):
    """Generate Basketball Reference-style player IDs from names."""
    try:
        parts = player_name.lower().split()
        last = parts[-1][:5]
        first = parts[0][:2]
        return f"{last}{first}01"
    except:
        return None

def get_player_image(player_id):
    """Return the direct Basketball Reference image URL for a player."""
    url = f"https://www.basketball-reference.com/req/202106291/images/headshots/{player_id}.jpg"
    return url  # Don't pre-check with requests; just give Streamlit the link


st.title("NBA Player Stats Explorer")
st.write("Search for players or find the closest match based on your own stats!")

mode = st.radio(
    "Choose what you want to do:",
    ["Search by Player", "Find Closest Player by Stats"]
)

if mode == "Search by Player":
    player_name = st.text_input("Enter player name:")
    if player_name:
        player_data = df[df["Player"].str.contains(player_name, case=False, na=False)]
        if not player_data.empty:
            st.subheader(f"Results for '{player_name}':")
            for _, row in player_data.iterrows():
                st.write(f"### {row['Player']} ({row['Team']})")
                
                img_url = get_player_image(row["Player-additional"])
                st.image(img_url, width=150)    
                
                st.dataframe(row.to_frame().T)
        else:
            st.warning("Player not found! Try checking spelling.")


if mode == "Find Closest Player by Stats":
    st.subheader("Find the closest matching player based on your stats")

    # Get numeric columns only
    numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()

    selected_stats = st.multiselect("Select the stats to compare:", numeric_cols)

    if selected_stats:
        user_input = {}
        for stat in selected_stats:
            user_input[stat] = st.number_input(f"Enter desired value for {stat}:", min_value=0.0)

        if st.button("Find Closest Player"):
            df_clean = df.dropna(subset=selected_stats).copy()

            # Calculate Euclidean distance between player stats & user input
            df_clean["distance"] = np.sqrt(((df_clean[selected_stats] - pd.Series(user_input))**2).sum(axis=1))

            # Get top 5 closest players
            closest = df_clean.sort_values("distance").head(5)

            st.subheader("Top 5 Closest Matches:")
            for _, row in closest.iterrows():
                st.write(f"### {row['Player']} ({row['Team']})")
                
                img_url = get_player_image(row["Player-additional"])
                st.image(img_url, width=150)  
                
                st.dataframe(row.to_frame().T)

            # Display the best match separately
            best_match = closest.iloc[0]
            st.success(f"Closest player: **{best_match['Player']}**")

st.markdown("---")
st.caption("NBA Stats Finder • Streamlit App")
