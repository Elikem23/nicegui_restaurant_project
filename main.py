from nicegui import ui, app
from sections import hero, welcome
from sections import discover

# Expose the assets folder to the nicegui server
app.add_static_files("/assets", "assets")

# link external icons to the
ui.add_head_html(
    """<link rel= "stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/7.0.1/css/all.min.css">"""
)

ui.add_head_html('<link rel="stylesheet" href="/assets/reset.css"/>')

hero.render()

welcome.display()

discover.gallery()

ui.run()
