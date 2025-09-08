from nicegui import ui, app


def gallery():
    with ui.element("div").style("background-image: url(/assets/food.jpg)").classes(
        " h-[300px]  w-screen flex flex-col justify-center items-center bg-cover bg-center"
    ):
        with ui.element("div").classes(
            "text-white font-bold text-center items-center bg-black/50 h-full w-full flex flex-col justify-center "
        ):
            ui.label("Discover").classes(" text-red").style(
                "font-family:dancing script,cursive;font-size:8rem"
            )
            ui.html("<h1> Delicious Corner </h1>").classes("text-7xl uppercase")

    with ui.row().classes("w-full item-end justify-evenly "):
        ui.image("./assets/discovery1.jpg").classes(
            "w-[400px] h-[400px] shadow-xl rounded-lg"
        )
        ui.image("./assets/discovery2.jpg").classes(
            "w-[400px] h-[400px] shadow-xl rounded-lg"
        )
        ui.image("./assets/mug.jpg").classes(
            "w-[400px] h-[400px]  shadow-xl rounded-lg"
        )
