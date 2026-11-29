from typing import Annotated

from fastapi import FastAPI
from pydantic import BaseModel, ConfigDict, Field


class PackingRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    items: Annotated[int, Field(strict=True, ge=0, le=1000)]
    box_capacity: Annotated[int, Field(strict=True, ge=1, le=100)]


app = FastAPI(title="Parcel Packing")


@app.get("/statusz")
def status():
    return {"status": "ready"}


@app.post("/pack")
def pack(request: PackingRequest):
    full_boxes, remainder = divmod(request.items, request.box_capacity)
    return {
        "full_boxes": full_boxes,
        "remainder": remainder,
        "total_boxes": full_boxes + (remainder != 0),
    }
