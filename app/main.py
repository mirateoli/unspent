from fastapi import FastAPI, HTTPException
from app.models import Entry, EntryCreate

app = FastAPI()

# temp in-memory storage

entries = []
current_id = 1


@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.post("/entries/", response_model=Entry)
async def create_entry(entry: EntryCreate) -> Entry:
    global current_id

    new_entry = entry.model_dump()
    new_entry["id"] = current_id

    entries.append(new_entry)
    current_id += 1

    return new_entry

@app.get("/entries/", response_model=list[Entry])
async def get_entries() -> list[Entry]:
    return entries

@app.get("/entries/{entry_id}", response_model=Entry)
async def get_entry(entry_id: int) -> Entry:
    for entry in entries:
        if entry_id == entry["id"]:
            return entry
    raise HTTPException(status_code=404)


