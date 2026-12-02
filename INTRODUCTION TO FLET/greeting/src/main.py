import flet as ft
from pages.home import home_page
from pages.greeting import greeting_page


def main(page: ft.Page):

    

    def on_route_change():
        page.views.clear()

        if page.route == "/":
            page.views.append(home_page(page))
        elif page.route == "/home":
            page.views.append(home_page(page))
        else:
            page.views.append(greeting_page(page))

        page.update()


    page.on_route_change=on_route_change

    on_route_change()

if __name__ == "__main__":
    ft.run(main)
