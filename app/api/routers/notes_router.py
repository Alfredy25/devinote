from fastapi import APIRouter
from starlette import status

from app.api.deps import DBSession, CurrentUser
from app.models.note import NoteRead, NoteCreate, NoteUpdate
from app.services.note_service import NoteService

router = APIRouter(prefix="/notes", tags=["notes"])


@router.get("/", response_model=list[NoteRead])
def list_notes(db: DBSession, user: CurrentUser):
    return NoteService(db).list_visible(user.id)

@router.post("/", response_model=NoteRead, status_code=status.HTTP_201_CREATED)
def create_note(note: NoteCreate, db: DBSession, user: CurrentUser):
    return NoteService(db).create(user.id, note)

@router.patch("/{note_id}", response_model=NoteRead)
def update_note(note_id: int, payload: NoteUpdate, db: DBSession, user: CurrentUser):
    return NoteService(db).update(user.id, note_id, payload)

@router.delete("/{note_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_note(note_id: int, db: DBSession, user: CurrentUser):
    return NoteService(db).delete(user.id, note_id)

