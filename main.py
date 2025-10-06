from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from uuid import UUID, uuid4
from datetime import datetime
from typing import List

app = FastAPI()

# In-memory store for models
model_registry = {}

# Pydantic model for incoming model registration
class Model(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    name: str
    version: str
    created_at: datetime = Field(default_factory=datetime.utcnow)

@app.post("/models", response_model=Model)
def register_model(model: Model):
    model_registry[str(model.id)] = model
    return model

@app.get("/models", response_model=List[Model])
def list_models():
    return list(model_registry.values())

@app.get("/models/{model_id}", response_model=Model)
def get_model(model_id: UUID):
    model = model_registry.get(str(model_id))
    if not model:
        raise HTTPException(status_code=404, detail="Model not found")
    return model