from plotly.graph_objs.surface.contours.x import Project
from pydantic import BaseModel

from typing import List, Optional

class Developer(BaseModel):
    name:str
    experience:Optional[int] = None

class Project(BaseModel):
    title:str
    description:Optional[str]=None
    language :Optional[List[str]]=[]
    lead_Developer:Developer