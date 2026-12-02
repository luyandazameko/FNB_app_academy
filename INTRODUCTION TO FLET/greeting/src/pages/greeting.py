import flet as ft
import pages.home as home


def greeting_page(page: ft.Page) -> ft.View:

    async def on_back(e):
            await page.push_route("/")
            page.update()

    

    body = ft.Container(
        expand=True,
        bgcolor="#0084a8",
        alignment=ft.Alignment.CENTER,
        content=ft.Column(
            alignment=ft.MainAxisAlignment.CENTER,
            controls=[
                ft.Container(
                    height=page.height * 0.85,
                    width=page.width * 0.5,
                    bgcolor="#ffffff",
                    border_radius=ft.BorderRadius.all(20),
                    padding=ft.Padding(40, 40, 40, 40),
                    content=ft.Column(
                        alignment=ft.MainAxisAlignment.CENTER,
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        controls=[
                            ft.Container(
                                padding=ft.Padding(0, 0, 0, 20),
                                content=ft.Button(
                                    content="Back",
                                    bgcolor="#0084a8",
                                    color="#ffffff",
                                    on_click=on_back,
                                ),
                            ),
                            ft.Container(
                                padding=ft.Padding(0, 0, 0, 20),
                                content=ft.Text(
                                    f"Hello, {home.user_name}!",
                                    size=40,
                                    weight=ft.FontWeight.BOLD,
                                    color="#000000",
                                ),
                            ),
                        ]
                    ),
                )
            ],
        ),
    )

    

    return ft.View(
        route="/greeting",
        expand=True,
        controls=[
            body
        ]
    )
