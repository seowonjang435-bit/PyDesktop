import sqlite3
from pathlib import Path

from pydesktop import App, Window, state
from pydesktop.ui import Button, Column, Dynamic, Input, Row, Text

DB = Path(__file__).with_name("notes.db")


def connect() -> sqlite3.Connection:
    connection = sqlite3.connect(DB)
    connection.execute(
        "create table if not exists notes (id integer primary key, body text not null)",
    )
    return connection


def load_notes() -> list[tuple[int, str]]:
    with connect() as connection:
        return list(connection.execute("select id, body from notes order by id desc"))


notes = state(load_notes())
draft = state("")
app = App("Notes")


def add_note() -> None:
    text = draft.value.strip()
    if not text:
        return
    with connect() as connection:
        connection.execute("insert into notes (body) values (?)", (text,))
    draft.set("")
    notes.set(load_notes())


def delete_note(note_id: int) -> None:
    with connect() as connection:
        connection.execute("delete from notes where id = ?", (note_id,))
    notes.set(load_notes())


@app.window
def main() -> Window:
    return Window(
        title="Notes",
        width=700,
        height=500,
        content=Column(
            Input(
                value=lambda: draft.value,
                placeholder="Write a note",
                on_change=lambda value: draft.set(value),
                on_submit=lambda value: add_note(),
            ),
            Button("Add", on_click=add_note),
            Dynamic(note_rows),
            padding=24,
            gap=12,
            background="#171717",
        ),
    )


def note_rows() -> Column:
    rows = [
        Row(
            Text(body),
            Button("Delete", on_click=lambda note_id=note_id: delete_note(note_id)),
            gap=8,
        )
        for note_id, body in notes.value
    ]
    return Column(*rows, gap=8)


app.run()
