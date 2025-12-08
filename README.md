

## Run the server

`uvicorn src.api.build:app --reload --port 8000`


## Build docker image and push that to docker hub 

`curl -X POST "http://localhost:8000/deploy"   -F "file=@testWebsite.zip"`



## Deploy script 

`uv run -m src.akash.deployment`# AkashPages
# AkashPages
# AkashPages
