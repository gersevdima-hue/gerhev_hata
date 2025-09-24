from sqlmodel import Session, select
from app.db.session import Session, engine
from app.models.services_model import Service
from typing import Optional

# CREATE
def create_service(name: str, unit: str, description: str):
    with Session(engine) as session:
        service = Service(name=name, unit=unit, description=description)
        session.add(service)
        session.commit()
        session.refresh(service)
        return service

# READ all
def get_all_services():
    with Session(engine) as session:
        return session.exec(select(Service)).all()

# READ by ID
def get_service_by_id( service_id: int) -> Optional[Service]:
    with Session(engine) as session:
        return session.get(Service, service_id)

# UPDATE
def update_service(
    service_id: int,
    name: Optional[str] = None,
    unit: Optional[str] = None,
    description: Optional[str] = None
):
    with Session(engine) as session:
        service = session.get(Service, service_id)
        if not service:
            return None
        if name is not None:
            service.name = name
        if unit is not None:
            service.unit = unit
        if description is not None:
            service.description = description
        session.add(service)
        session.commit()
        session.refresh(service)
        return service

# DELETE
def delete_service(service_id: int) -> bool:
    with Session(engine) as session:
        service = session.get(Service, service_id)
        if not service:
            return False
        session.delete(service)
        session.commit()
        return True
