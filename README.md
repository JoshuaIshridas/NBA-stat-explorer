 NBA Player Stats Explorer

A Streamlit web app that lets you search NBA player stats for the 2024-25 season and find the closest matching player based on your own custom stats.

## Features

- **Search by Player** — Look up any NBA player and view their full stats alongside their headshot
-  **Find Closest Player by Stats** — Enter your own stat values and find the top 5 most similar NBA players using Euclidean distance

## How to Run Locally

1. **Clone the repo**
```bash
   git clone https://github.com/JoshuaIshridas/NBA-stat-explorer.git
   cd NBA-stat-explorer
```

2. **Install dependencies**
```bash
   pip install -r requirements.txt
```

3. **Add the data file**
   Place `NBA player stats 24-25.csv` in the root project folder.

4. **Run the app**
```bash
   streamlit run app.py
```
