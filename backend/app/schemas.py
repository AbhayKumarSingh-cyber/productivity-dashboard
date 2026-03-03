from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List


# Worker Schemas
class WorkerBase(BaseModel):
    worker_id: str
    name: str


class WorkerCreate(WorkerBase):
    pass


class WorkerResponse(WorkerBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


# Workstation Schemas
class WorkstationBase(BaseModel):
    station_id: str
    name: str
    station_type: Optional[str] = None


class WorkstationCreate(WorkstationBase):
    pass


class WorkstationResponse(WorkstationBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


# Event Schemas
class EventBase(BaseModel):
    timestamp: datetime
    worker_id: str
    workstation_id: str
    event_type: str
    confidence: Optional[float] = 0.0
    count: int = 1


class EventCreate(EventBase):
    pass


class EventResponse(EventBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


# Metric Schemas
class WorkerMetrics(BaseModel):
    worker_id: str
    name: str
    total_active_time_seconds: float
    total_idle_time_seconds: float
    utilization_percentage: float
    total_units_produced: int
    units_per_hour: float


class WorkstationMetrics(BaseModel):
    station_id: str
    name: str
    occupancy_time_seconds: float
    utilization_percentage: float
    total_units_produced: int
    throughput_rate: float


class FactoryMetrics(BaseModel):
    total_productive_time_seconds: float
    total_production_count: int
    average_production_rate: float
    average_utilization_percentage: float
    total_workers: int
    total_workstations: int
    active_workers: int
    active_workstations: int


class DashboardData(BaseModel):
    factory: FactoryMetrics
    workers: List[WorkerMetrics]
    workstations: List[WorkstationMetrics]