from dotenv import load_dotenv
load_dotenv()
import requests
import os

AKASH_API_KEY = os.getenv("AKASH_API_KEY")

def get_or_create_certificate():
    url = "https://console-api.akash.network/v1/certificates"
    headers = {
        "accept": "application/json",
        "x-api-key": AKASH_API_KEY
    }

    resp = requests.post(url, headers=headers)
    print("\n----- CERTIFICATE API RAW RESPONSE -----")
    print("STATUS:", resp)
    print("TEXT:", resp.text)
    print("----------------------------------------\n")

    data = resp.json()["data"]

    # data is an OBJECT, not a LIST
    certPem = data["certPem"]
    pubkeyPem = data["pubkeyPem"]
    keyPem = data["encryptedKey"]  # THIS IS YOUR PRIVATE KEY

    return certPem, keyPem


def create_lease_and_manifest(dseq, gseq, oseq, provider, manifest):
    certPem, keyPem = get_or_create_certificate()

    url = "https://console-api.akash.network/v1/leases"

    headers = {
        "accept": "application/json",
        "x-api-key": AKASH_API_KEY,
        "content-type": "application/json"
    }

    body = {
        "manifest": manifest,
        "certificate": {
            "certPem": certPem,
            "keyPem": keyPem
        },
        "leases": [
            {
                "dseq": str(dseq),
                "gseq": gseq,
                "oseq": oseq,
                "provider": provider
            }
        ]
    }

    resp = requests.post(url, json=body, headers=headers)
    print("Lease + Manifest Status:", resp.status_code)
    print("Response:", resp.text)

    if resp.status_code != 200:
        raise Exception("Lease creation failed", resp.text)

    return resp.json()


# cert= get_or_create_certificate()
# print(cert)