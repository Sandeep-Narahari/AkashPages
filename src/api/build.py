from dotenv import load_dotenv
load_dotenv()
from fastapi import FastAPI, UploadFile, File
from fastapi.responses import JSONResponse
import os
import shutil
import uuid
from src.upload.docker_utils import docker_login, build_image, push_image

app = FastAPI()

def find_site_root(repo_path):
    contents = os.listdir(repo_path)

    # ignore repo.zip
    contents = [c for c in contents if c != "repo.zip"]

    # Case: only one folder inside (example: testWebsite)
    for item in contents:
        full = os.path.join(repo_path, item)
        if os.path.isdir(full):
            return full  # RETURN PATH TO testWebsite

    print(repo_path,"XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXx")
    return repo_path  # fallback if no folder found



def generate_dockerfile(site_root):
    dockerfile = """
FROM nginx:stable-alpine
RUN rm -rf /usr/share/nginx/html/*
COPY . /usr/share/nginx/html
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
"""
    dockerfile_path = os.path.join(site_root, "Dockerfile")
    with open(dockerfile_path, "w") as f:
        f.write(dockerfile)

    print("Dockerfile created at:", dockerfile_path)


DOCKER_USERNAME= os.getenv("DOCKER_USERNAME")
@app.post("/deploy")
async def deploy_repo(file: UploadFile = File(...)):
    repo_id = str(uuid.uuid4())
    repo_path = f"uploads/{repo_id}"
    os.makedirs(repo_path, exist_ok=True)

    zip_path = f"{repo_path}/repo.zip"
    with open(zip_path, "wb") as f:
        shutil.copyfileobj(file.file, f)

    # Extract ZIP
    shutil.unpack_archive(zip_path, repo_path)

    # Fix nested folder issue
    contents = os.listdir(repo_path)
    if len(contents) == 1 and os.path.isdir(os.path.join(repo_path, contents[0])):
        nested = os.path.join(repo_path, contents[0])
        for item in os.listdir(nested):
            shutil.move(os.path.join(nested, item), repo_path)
        shutil.rmtree(nested)

    # Find actual site folder
    site_root = find_site_root(repo_path)
    print("Site root:", site_root)

    # Put Dockerfile inside the site folder
    generate_dockerfile(site_root)

    # Correct image name
    image_name = f"{DOCKER_USERNAME}/{repo_id}:latest"
    print("Image name:", image_name)

    # Build FROM the actual website folder
    docker_login()
    build_image(image_name, site_root)   # FIXED HERE ✔
    push_image(image_name)

    return {"status": "success", "image": image_name}
