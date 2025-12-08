from dotenv import load_dotenv

from src.akash.bid import get_bids
from src.akash.lease import create_lease_and_manifest
from src.akash.sdl import generate_sdl
load_dotenv()
import requests
import os

AKASH_API_KEY = os.getenv("AKASH_API_KEY")
BASE_URL = "https://console-api.akash.network/v1/deployments"

def create_deployment(sdl, deposit=5):
    headers = {
        "accept": "application/json",
        "x-api-key": f"{AKASH_API_KEY}",
        "Content-Type": "application/json"
    }

    body = {
        "data": {
            "sdl": sdl,
            "deposit": deposit
        }
    }

    response = requests.post(BASE_URL, json=body, headers=headers)

    if response.status_code != 201:
        print("Error creating deployment:", response.text)
        return None

    return response.json()




# sdl = generate_sdl(
#     image="sandeep11111111111/9154149a-8e47-47ee-ab49-fb25c7589527:latest",
#     cpu="0.1",
#     memory="64Mi",
#     storage="300Mi",
#     price="100000",
#     domain="akash.autonomy.network"
# )

# print(sdl,"DDDDDDDDDDDDDDDDDDDDDDD")
# deploy = create_deployment(sdl)

# dseq = deploy["data"]["dseq"]
# manifest = deploy["data"]["manifest"]

# bids = get_bids(dseq)

# best = sorted(bids["data"], key=lambda x: float(x["bid"]["price"]["amount"]))[0]
# provider = best["bid"]["id"]["provider"]
# gseq = best["bid"]["id"]["gseq"]
# oseq = best["bid"]["id"]["oseq"]

# lease_response = create_lease_and_manifest(
#     dseq=dseq,
#     gseq=gseq,
#     oseq=oseq,
#     provider=provider,
#     manifest=manifest
# )

# print(lease_response)



def get_deployment(dseq):
    url = f"https://console-api.akash.network/v1/deployments/{dseq}"
    headers = { "accept": "application/json", "x-api-key": AKASH_API_KEY }
    resp = requests.get(url, headers=headers)
    print(resp.status_code, resp.text)
    return resp.json()
get_deployment("24520315")
