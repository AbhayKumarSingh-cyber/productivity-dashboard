from sqlalchemy.orm import Session
from datetime import datetime
from typing import List, Optional
import hashlib

from . import models, schemas


def get_worker_by_worker_id(db: Session, worker_id: str) -> Optional[models.Worker]:
    return db.query(models.Worker).filter(models.Worker.worker_id == worker_id).first()


def get_workstation_by_station_id(db: Session, station_id: str) -> Optional[models.Workstation]:
    return db.query(models.Workstation).filter(models.Workstation.station_id == station_id).first()


def create_worker(db: Session, worker: schemas.WorkerCreate) -> models.Worker:
    db_worker = models.Worker(**worker.model_dump())
    db.add(db_worker)
    db.commit()
    db.refresh(db_worker)
    return db_worker


def create_workstation(db: Session, workstation: schemas.WorkstationCreate) -> models.Workstation:
    db_workstation = models.Workstation(**workstation.model_dump())
    db.add(db_workstation)
    db.commit()
    db.refresh(db_workstation)
    return db_workstation


def create_event(db: Session, event: schemas.EventCreate) -> models.Event:
    # Get or create worker
    worker = get_worker_by_worker_id(db, event.worker_id)
    if not worker:
        worker = create_worker(db, schemas.WorkerCreate(
            worker_id=event.worker_id, 
            name=f"Worker {event.worker_id}"
        ))
    
    # Get or create workstation
    workstation = get_workstation_by_station_id(db, event.workstation_id)
    if not workstation:
        workstation = create_workstation(db, schemas.WorkstationCreate(
            station_id=event.workstation_id,
            name=f"Station {event.workstation_id}",
            station_type="assembly"
        ))
    
    db_event = models.Event(
        timestamp=event.timestamp,
        worker_id=worker.id,
        workstation_id=workstation.id,
        event_type=event.event_type,
        confidence=event.confidence,
        count=event.count
    )
    db.add(db_event)
    db.commit()
    db.refresh(db_event)
    return db_event


def create_events_bulk(db: Session, events: List[schemas.EventCreate]) -> List[models.Event]:
    """Bulk create events with deduplication"""
    created_events = []
    
    for event in events:
        # Create hash for deduplication
        event_hash = hashlib.md5(
            f"{event.timestamp}{event.worker_id}{event.workstation_id}{event.event_type}".encode()
        ).hexdigest()
        
        # Simple deduplication - check if similar event exists within 1 second
        existing = db.query(models.Event).filter(
            models.Event.timestamp == event.timestamp,
            models.Event.worker_id == event.worker_id,
            models.Event.workstation_id == event.workstation_id,
            models.Event.event_type == event.event_type
        ).first()
        
        if not existing:
            created_event = create_event(db, event)
            created_events.append(created_event)
    
    return created_events


def get_all_workers(db: Session) -> List[models.Worker]:
    return db.query(models.Worker).all()


def get_all_workstations(db: Session) -> List[models.Workstation]:
    return db.query(models.Workstation).all()


def get_events_for_time_range(
    db: Session, 
    start_time: Optional[datetime] = None, 
    end_time: Optional[datetime] = None
) -> List[models.Event]:
    query = db.query(models.Event)
    
    if start_time:
        query = query.filter(models.Event.timestamp >= start_time)
    if end_time:
        query = query.filter(models.Event.timestamp <= end_time)
    
    return query.order_by(models.Event.timestamp).all()