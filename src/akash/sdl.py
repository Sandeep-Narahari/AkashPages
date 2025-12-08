


def generate_sdl(image, cpu="0.1", memory="64Mi", storage="200Mi", price="100000", domain="*"):

    sdl = f"""
---
version: "2.0"
services:
  akashpages:
    image: {image}
    expose:
      - port: 80
        as: 80
        to:
          - global: true
        accept:
          - {domain}
profiles:
  compute:
    akashpages:
      resources:
        cpu:
          units: {cpu}
        memory:
          size: {memory}
        storage:
          - size: {storage}
  placement:
    dcloud:
      pricing:
        akashpages:
          denom: ibc/170C677610AC31DF0904FFE09CD3B5C657492170E7E52372E48756B71E56F2F1
          amount: 100000
      signedBy:
        anyOf:
          - akash1365yvmc4s7awdyj3n2sav7xfx76adc6dnmlx63
        allOf: []
deployment:
  akashpages:
    dcloud:
      profile: akashpages
      count: 1
"""

    return sdl


# sdl = generate_sdl(
#     image="sandeep11111111111/9154149a-8e47-47ee-ab49-fb25c7589527:latest",
#     cpu="0.1",
#     memory="64Mi",
#     storage="300Mi",
#     price="100000",
#     domain="akashpages.autonomy.network"
# )
# print(sdl)


# deploy= create_deployment(sdl)
# print(deploy)


# 1. Create deployment
# deploy = create_deployment(sdl, deposit=1000000)

# dseq = deploy["data"]["dseq"]
# manifest = deploy["data"]["manifest"]

# # 2. Get bids
# bids = get_bids(dseq)

# # pick cheapest provider
# best = sorted(bids["data"], key=lambda x: float(x["bid"]["price"]["amount"]))[0]
# provider = best["bid"]["id"]["provider"]
# gseq = best["bid"]["id"]["gseq"]
# oseq = best["bid"]["id"]["oseq"]

# # 3. Create lease + send manifest
# lease_response = create_lease_and_manifest(
#     dseq=dseq,
#     gseq=gseq,
#     oseq=oseq,
#     provider=provider,
#     manifest=manifest
# )

# print(lease_response)
