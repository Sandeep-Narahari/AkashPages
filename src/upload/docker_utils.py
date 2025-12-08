import docker
import os
from dotenv import load_dotenv

load_dotenv()

DOCKER_USERNAME = os.getenv("DOCKER_USERNAME")
DOCKER_TOKEN = os.getenv("DOCKER_TOKEN")

client = docker.from_env()

def docker_login():
    client.login(username=DOCKER_USERNAME, password=DOCKER_TOKEN)

def build_image(image_name, path):
    print("Building Docker image...")
    image, logs = client.images.build(path=path, tag=image_name)

    for chunk in logs:
        if "stream" in chunk:
            print(chunk["stream"].strip())

        if "error" in chunk:
            raise Exception("Docker build failed: " + chunk["error"])

    return image


def push_image(image_name):
    print("Pushing image to Docker Hub...")
    for line in client.images.push(image_name, stream=True, decode=True):
        print(line)
