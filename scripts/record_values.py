import os, requests

LEADERBOARD_URL = "https://raw.githubusercontent.com/exofri/ensim-trade-center/refs/heads/main/docs/data/leaderboard.json"
MY_ID = "e2606220"
TRADERS = [MY_ID, "random_trader", "random_buyer", "random_seller"]
FILE = "value_history.csv"

resp = requests.get(LEADERBOARD_URL, proxies={"http": None, "https": None}, timeout=(10, 20))
resp.raise_for_status()
data = resp.json()
values = {row["id"]: row["total_value"] for row in data["leaderboard"]}
stamp = data["generated_at"]

# create the file with a header the first time
if not os.path.exists(FILE):
    with open(FILE, "w") as f:
        f.write("generated_at,me,random_trader,random_buyer,random_seller\n")

# skip if this market tick is already recorded (the workflow runs more often than the market)
with open(FILE) as f:
    last = f.read().strip().splitlines()[-1]
if last.startswith(stamp):
    print("Tick already recorded:", stamp)
else:
    with open(FILE, "a") as f:
        f.write(stamp + "," + ",".join(str(values.get(t, "")) for t in TRADERS) + "\n")
    print("Recorded:", stamp, {t: values.get(t) for t in TRADERS})
