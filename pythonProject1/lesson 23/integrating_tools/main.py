from fastapi import FastAPI
from numpy.random import sample

from models import Developer,Project


app = FastApi()

@app.post("/developers")
def create_developer(developer:Developer):
    return{"message":"Developer created successfully","developer":developer}

@app.post("/projects")
def create_project(project:Project):
    return{"message":"Project created successfully","project":project}

@app.get("/project")
def get_projetcs():
    # this is a sample project, in a real application you'd fetch this from database
    sample_project=Project(
        title="Sample project",
        description="This is a sample project",
        language=["Python","JavaScript"],
        lead_Developer=Developer(name="Erona",experience=9)

    )
    return {"projects":[sample_project]}
