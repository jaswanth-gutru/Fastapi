from fastapi import FastAPI
from pydantic import BaseModel

app= FastAPI()

notes=[]

notes = []

class Note(BaseModel):
    title: str
    content: str

@app.get("/")
def home():
    return {"message": "My first FastAPI app"}

@app.post("/notes")
def create_note(note: Note):
    new_note = {
        "id": len(notes) + 1,
        "title": note.title,
        "content": note.content
    }

    notes.append(new_note)

    return new_note

@app.get("/notes")
def get_notes():
    return notes

@app.get("/notes/{note_id}")
def get_note(note_id: int):
    for note in notes:
        if note["id"] == note_id:
            return note

    return {"error": "Note not found"}

@app.put("/notes/{note_id}")
def update_note(note_id: int, updated_note: Note):
    for note in notes:
        if note["id"] == note_id:
            note["title"] = updated_note.title
            note["content"] = updated_note.content
            return note

    return {"error": "Note not found"}

@app.delete("/notes/{note_id}")
def delete_note(note_id: int):
    for note in notes:
        if note["id"] == note_id:
            notes.remove(note)
            return {"message": "Note deleted"}

    return {"error": "Note not found"}





         
    