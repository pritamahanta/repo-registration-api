from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from urllib.parse import urlparse
from fastapi.responses import JSONResponse
import uuid


app = FastAPI() 


repos = {}


class Repo_create(BaseModel):
    url: str 


@app.post("/repo/create")
def create_repo(url : Repo_create):

    parsed_url = urlparse(url.url)

    if(parsed_url.scheme != 'https' or parsed_url.netloc != 'github.com'):
        raise HTTPException(status_code=400, detail="Invalid url") 

    path = parsed_url.path
    parts = path.strip("/").split("/")

    if(len(parts) != 2 or not all(parts)):
        raise HTTPException(status_code=400, detail="Invalid repository path")

    owner = parts[0].lower()
    name = parts[1].lower().removesuffix(".git")

    if not name:
        raise HTTPException(status_code=400, detail="Invalid repository name")

    repo_id = next((k for k, v in repos.items() if v == repo_data), None)
    repo_data = {"owner" : owner, "name": name}

    if repo_id is not None:

        return JSONResponse(
                            status_code=200, 
                            content={
                                "message": "Repo is already there",
                                "id": repo_id,
                                **repo_data
                            })

    repo_id = str(uuid.uuid4())
    repos[repo_id] = repo_data

    return JSONResponse(
        status_code=201, 
        content={
        "message": "Repo has been created successfully",
        "id": repo_id,
        **repo_data
    })


@app.get("/health")
def health_check():
    return {'message' : 'ok'} 


