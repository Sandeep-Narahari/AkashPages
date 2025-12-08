from dotenv import load_dotenv
load_dotenv()

import requests
import os

AKASH_API_KEY = os.getenv("AKASH_API_KEY")

def get_bids(dseq):
    url = f"https://console-api.akash.network/v1/bids/{dseq}"

    headers = {
        "accept": "application/json",
        "x-api-key": AKASH_API_KEY
    }

    resp = requests.get(url, headers=headers)

    print("Status:", resp.status_code)
    print("Response:", resp.text)

    return resp.json()

# bids=get_bids("24511134")

# print(bids)
