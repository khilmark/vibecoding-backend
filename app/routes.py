from pydantic import BaseModel, Field
from typing import List
from fastapi import APIRouter


# -----------------------------
# Pydantic models (schema)
# -----------------------------

class StartLocation(BaseModel):
    address: str = Field(..., example="Москва, Патриаршие пруды")


class RouteRequest(BaseModel):
    start: StartLocation
    timeBudgetMinutes: int = Field(..., example=90)
    transport: str = Field("walk", example="walk")


class RouteStop(BaseModel):
    id: str
    name: str
    lat: float
    lon: float
    description: str
    visitMinutes: int


class RouteResponse(BaseModel):
    stops: List[RouteStop]
    totalWalkMinutes: int
    totalVisitMinutes: int
    totalMinutes: int
    polyline: str


# -----------------------------
# Router
# -----------------------------

router = APIRouter()


@router.post("/route", response_model=RouteResponse)
async def generate_route(request: RouteRequest):
    """
    Заглушка маршрута:
    — выдаёт несколько фейковых точек вокруг Москвы
    — пока без геокодера, без OSRM, просто тестовый формат
    """

    fake_stops = [
        RouteStop(
            id="poi_1",
            name="Фейковая точка 1",
            lat=55.751244,
            lon=37.618423,
            description="Пример описания точки.",
            visitMinutes=15,
        ),
        RouteStop(
            id="poi_2",
            name="Фейковая точка 2",
            lat=55.753605,
            lon=37.621094,
            description="Ещё одно примерное описание.",
            visitMinutes=20,
        ),
    ]

    # Фейковая polyline (просто прямая)
    fake_polyline = "gfo}EtohhUxD@bAxJmGF"

    return RouteResponse(
        stops=fake_stops,
        totalWalkMinutes=25,
        totalVisitMinutes=35,
        totalMinutes=60,
        polyline=fake_polyline,
    )