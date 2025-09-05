from nicegui import ui, app

app.add_static_files("/assets","assets")


def display():
    ui.label("Welcome page")
     #big container
    