from pydesktop import App, Window, state
from pydesktop.ui import Button, Column, Text

count = state(0)
app = App("Counter")


@app.window
def main() -> Window:
    return Window(
        title="Counter",
        width=400,
        height=300,
        content=Column(
            Text(lambda: f"Count: {count.value}"),
            Button("Increase", on_click=lambda: count.set(count.value + 1)),
            padding=24,
            gap=12,
            background="#171717",
        ),
    )


app.run()
