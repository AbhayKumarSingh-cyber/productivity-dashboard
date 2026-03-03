from sqlalchemy.orm import Session
from datetime import datetime, timedelta
from typing import List, Dict, Tuple
from collections import defaultdict

from . import models
from .schemas import WorkerMetrics, WorkstationMetrics, FactoryMetrics


# Default time window for metrics calculation
DEFAULT_TIME_WINDOW_HOURS = 8  # Assume 8-hour shift


def calculate_worker_metrics(
    db: Session,
    worker: models.Worker,
    events: List[models.Event],
    time_window_hours: int = DEFAULT_TIME_WINDOW_HOURS
) -> WorkerMetrics:
    """Calculate metrics for a single worker"""
    
    # Filter events for this worker
    worker_events = [e for e in events if e.worker_id == worker.id]
    
    # Sort by timestamp
    worker_events.sort(key=lambda x: x.timestamp)
    
    active_time = 0.0  # seconds
    idle_time = 0.0   # seconds
    total_units = 0
    
    # Calculate time-based metrics
    for i in range(len(worker_events) - 1):
        current_event = worker_events[i]
        next_event = worker_events[i + 1]
        
        time_diff = (next_event.timestamp - current_event.timestamp).total_seconds()
        
        if current_event.event_type == "working":
            active_time += time_diff
        elif current_event.event_type == "idle":
            idle_time += time_diff
    
    # Count product events
    for event in worker_events:
        if event.event_type == "product_count":
            total_units += event.count
    
    # Calculate percentages and rates
    total_time = active_time + idle_time
    utilization = (active_time / total_time * 100) if total_time > 0 else 0.0
    
    # Units per hour
    hours_in_window = time_window_hours
    units_per_hour = total_units / hours_in_window if hours_in_window > 0 else 0.0
    
    return WorkerMetrics(
        worker_id=worker.worker_id,
        name=worker.name,
        total_active_time_seconds=active_time,
        total_idle_time_seconds=idle_time,
        utilization_percentage=round(utilization, 2),
        total_units_produced=total_units,
        units_per_hour=round(units_per_hour, 2)
    )


def calculate_workstation_metrics(
    db: Session,
    workstation: models.Workstation,
    events: List[models.Event],
    time_window_hours: int = DEFAULT_TIME_WINDOW_HOURS
) -> WorkstationMetrics:
    """Calculate metrics for a single workstation"""
    
    # Filter events for this workstation
    station_events = [e for e in events if e.workstation_id == workstation.id]
    station_events.sort(key=lambda x: x.timestamp)
    
    occupancy_time = 0.0
    total_units = 0
    
    # Calculate occupancy (any non-absent event)
    for i in range(len(station_events) - 1):
        current_event = station_events[i]
        next_event = station_events[i + 1]
        
        time_diff = (next_event.timestamp - current_event.timestamp).total_seconds()
        
        if current_event.event_type in ["working", "idle"]:
            occupancy_time += time_diff
        
        if current_event.event_type == "product_count":
            total_units += current_event.count
    
    # Total time window in seconds
    total_window_seconds = time_window_hours * 3600
    utilization = (occupancy_time / total_window_seconds * 100) if total_window_seconds > 0 else 0.0
    
    # Throughput rate (units per hour)
    hours_in_window = time_window_hours
    throughput_rate = total_units / hours_in_window if hours_in_window > 0 else 0.0
    
    return WorkstationMetrics(
        station_id=workstation.station_id,
        name=workstation.name,
        occupancy_time_seconds=occupancy_time,
        utilization_percentage=round(utilization, 2),
        total_units_produced=total_units,
        throughput_rate=round(throughput_rate, 2)
    )


def calculate_factory_metrics(
    db: Session,
    workers: List[models.Worker],
    workstations: List[models.Workstation],
    events: List[models.Event],
    time_window_hours: int = DEFAULT_TIME_WINDOW_HOURS
) -> FactoryMetrics:
    """Calculate factory-level metrics"""
    
    total_productive_time = 0.0
    total_production_count = 0
    total_utilization = 0.0
    
    active_workers = set()
    active_workstations = set()
    
    # Calculate worker-level metrics
    worker_metrics = []
    for worker in workers:
        wm = calculate_worker_metrics(db, worker, events, time_window_hours)
        worker_metrics.append(wm)
        total_productive_time += wm.total_active_time_seconds
        total_utilization += wm.utilization_percentage
        if wm.total_active_time_seconds > 0:
            active_workers.add(worker.worker_id)
    
    # Calculate workstation-level metrics
    workstation_metrics = []
    for workstation in workstations:
        sm = calculate_workstation_metrics(db, workstation, events, time_window_hours)
        workstation_metrics.append(sm)
        total_production_count += sm.total_units_produced
        if sm.occupancy_time_seconds > 0:
            active_workstations.add(workstation.station_id)
    
    # Average metrics
    num_workers = len(workers) if workers else 1
    avg_utilization = total_utilization / num_workers if num_workers > 0 else 0.0
    
    # Average production rate (units per hour across all workers)
    hours_in_window = time_window_hours
    total_workers = len(workers)
    avg_production_rate = (total_production_count / hours_in_window / total_workers) if (hours_in_window > 0 and total_workers > 0) else 0.0
    
    return FactoryMetrics(
        total_productive_time_seconds=total_productive_time,
        total_production_count=total_production_count,
        average_production_rate=round(avg_production_rate, 2),
        average_utilization_percentage=round(avg_utilization, 2),
        total_workers=len(workers),
        total_workstations=len(workstations),
        active_workers=len(active_workers),
        active_workstations=len(active_workstations)
    )


def get_dashboard_data(db: Session) -> dict:
    """Get complete dashboard data"""
    
    # Get all entities
    workers = db.query(models.Worker).all()
    workstations = db.query(models.Workstation).all()
    events = db.query(models.Event).all()
    
    # Calculate metrics
    factory_metrics = calculate_factory_metrics(db, workers, workstations, events)
    worker_metrics = [calculate_worker_metrics(db, w, events) for w in workers]
    workstation_metrics = [calculate_workstation_metrics(db, s, events) for s in workstations]
    
    return {
        "factory": factory_metrics,
        "workers": worker_metrics,
        "workstations": workstation_metrics
    }