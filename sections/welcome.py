from nicegui import ui, app


def display():
    with ui.grid(columns=2).classes("w-screen gap-x-12 item-start justify-between "):
        with ui.column().classes("gap-4 items-center justify-center"):
            ui.label("Breakfast Joint").classes("text-4xl uppercase italic ").style(
                "color:red"
            )
            ui.html("<h1> Welcome </h1>").classes("text-8xl uppercase")
            ui.label(
                "Morning sunshine! Delicious corner is your go-to spot for tasty breakfast dishes that will fuel your day"
            ).classes("text-3xl")
        with ui.column().classes("w-full item-end"):
            ui.image("./assets/welcome.jpg").classes(
                "w-[400px] h-[400px] shadow-xl rounded-lg"
            )
