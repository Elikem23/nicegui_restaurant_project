from nicegui import ui

ui.add_head_html(
    """<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Dancing+Script:wght@400..700&family=Montserrat:ital,wght@0,100..900;1,100..900&display=swap" rel="stylesheet">"""
)


def render():
    # big container
    with ui.element("div").style("background-image: url(./assets/hero.jpg)").classes(
        "h-screen w-screen flex flex-col justify-center items-center bg-cover bg-center"
    ):
        # navbar
        with ui.element("nav").classes(
            "flex flex-row justify-between w-full fixed left-0 top-0 px-20 py-10 "
        ).style(
            "justify-content:space-around; list-style:none; align-items:center;padding:0; margin:0; font-size:20px; font-weight:bold"
        ):
            # logo
            ui.label("LOGO").classes("text-red font-bold text-3xl ").style(
                "justify-content:space-around; align-items:center;"
            )
            # navlinks
            navlinks = [
                {"title": "Home", "path": "/"},
                {"title": "Menu", "path": "/"},
                {"title": "About", "path": "/"},
                {"title": "Gallery", "path": "/"},
                {"title": "Blog", "path": "/"},
                {"title": "Contact", "path": "/"},
            ]
            with ui.row():
                for item in navlinks:
                    ui.link(item["title"], item["path"]).classes(
                        "no-underline uppercase text-white font-bold "
                    )

            # Socials
            with ui.row().classes("font-bold"):
                ui.html('<i class="fa-brands fa-square-facebook"></i> ').classes(
                    "font-bold text-4xl"
                )
                ui.html('<i class="fa-brands fa-instagram"></i> ').classes(
                    "font-bold text-4xl"
                )
        # Text
        with ui.element("div").classes(
            "text-red font-bold text-center bg-black/50 h-full w-full flex flex-col items-center justify-center "
        ):
            ui.label("Welcome to").classes("text-8xl").style(
                "font-family:dancing script,cursive;font-size:8rem,color:#ffff;"
            )
            ui.html("<h1> Delicious Corner </h1>").classes("text-7xl uppercase")
            ui.button("Look Menu", color="white").classes("rounded-xl")
