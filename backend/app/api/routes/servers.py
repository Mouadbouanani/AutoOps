from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from backend.app.db.database import get_db
from backend.app.models.server import Server
from backend.app.schemas.server import (
    ServerCreate,
    ServerUpdate,
    ServerResponse
)

router = APIRouter(
    prefix="/api/servers",
    tags=["Servers"]
)


@router.post(
    "/",
    response_model=ServerResponse,
    status_code=status.HTTP_201_CREATED
)
def create_server(
    server_data: ServerCreate,
    db: Session = Depends(get_db)
):
    existing_server = db.query(Server).filter(
        Server.ip_address == server_data.ip_address
    ).first()

    if existing_server:
        raise HTTPException(
            status_code=400,
            detail="A server with this IP address already exists"
        )

    new_server = Server(**server_data.model_dump())

    db.add(new_server)
    db.commit()
    db.refresh(new_server)

    return new_server


@router.get("/", response_model=list[ServerResponse])
def get_servers(db: Session = Depends(get_db)):
    return db.query(Server).all()


@router.get("/{server_id}", response_model=ServerResponse)
def get_server(server_id: int, db: Session = Depends(get_db)):
    server = db.query(Server).filter(
        Server.id == server_id
    ).first()

    if not server:
        raise HTTPException(status_code=404, detail="Server not found")

    return server


@router.put("/{server_id}", response_model=ServerResponse)
def update_server(
    server_id: int,
    server_data: ServerUpdate,
    db: Session = Depends(get_db)
):
    server = db.query(Server).filter(
        Server.id == server_id
    ).first()

    if not server:
        raise HTTPException(status_code=404, detail="Server not found")

    update_data = server_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(server, key, value)

    db.commit()
    db.refresh(server)

    return server


@router.delete("/{server_id}")
def delete_server(server_id: int, db: Session = Depends(get_db)):
    server = db.query(Server).filter(
        Server.id == server_id
    ).first()

    if not server:
        raise HTTPException(status_code=404, detail="Server not found")

    db.delete(server)
    db.commit()

    return {"message": "Server deleted successfully"}
