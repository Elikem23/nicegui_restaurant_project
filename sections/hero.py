from nicegui import ui


def render():
    #big container
    with ui.element("div").style("background-image: url(./assets/mainhero.jpg)").classes('h-screen w-screen flex flex-col justify-center items-center bg-cover bg-center'):
        # navbar
        with ui.element("nav").classes("flex flex-row justify-between items-center  w-full fixed left-0 top-0 px-20 py-10"):
            # logo
            ui.label("LOGO").classes("text-white font-bold text-3xl")
            # navlinks
            navlinks= [
                {"title":"Home","path":"/"},
                {"title": "Menu", "path":"/"},
                {"title": "About", "path":"/"},
                {"title": "Gallery", "path":"/"},
                {"title": "Blog", "path":"/"},
                {"title": "Contact", "path":"/"}
            ]
            with ui.row():
              for item in navlinks:
               ui.link(item["title"], item["path"]).classes("no-underline uppercase text-white font-bold")

            # Socials
            with ui.row().classes("font-bold"):
               ui.html('<i class="fa-brands fa-square-facebook"></i> ').classes("font-bold text-4xl")
               ui.html('<i class="fa-brands fa-instagram"></i> ').classes("font-bold text-4xl")
        # Text
        with ui.element("div").classes("text-red font-bold text-center"):
           ui.label("Welcome to").classes("text-3xl")
           ui.html("<h1> Delicious Corner </h1>").classes("text-7xl uppercase")
           ui.button("Look Menu", color="white").classes("rounded-2xl")
