import flet as ft

user_name = ""

def home_page(page: ft.Page) -> ft.View:

    def close_dialog(e):
        page.pop_dialog()
    
    async def go_to_greeting(e):
        global user_name
        user_name = username.value.strip()

        if not user_name:
            page.show_dialog(
                ft.AlertDialog(
                    modal=True,
                    title=ft.Text("Name required"),
                    content=ft.Text("Please enter your full name before continuing."),
                    actions=[
                        ft.TextButton("OK", on_click=close_dialog),
                    ],
                )
            )
            return
        
        await page.push_route("/greeting")
        page.update()


    username = ft.TextField(
        hint_text="Enter Your Full Name",
        text_style=ft.TextStyle(
            color="#0084a8",
        ),
        helper_style=ft.TextStyle(color = ft.Colors.RED),
        width=page.width * 0.5,
        border_color="#0084a8",
        border_radius=ft.BorderRadius.all(10),
        content_padding=ft.Padding(10, 10, 10, 10),
    )

    body = body = ft.Container(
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
                                content=ft.Text(
                                    "Greet Me",
                                    size=40,
                                    weight=ft.FontWeight.BOLD,
                                    color="#0084a8",
                                ),
                            ),

                            #username field
                            ft.Row(
                                controls=[
                                    ft.Icon(
                                        icon=ft.Icons.PERSON,
                                        color="#0084a8",
                                    ),
                                    ft.Text(
                                        "Full Name",
                                        size=15,
                                        weight=ft.FontWeight.BOLD,
                                        color="#0084a8",
                                    )
                                ],
                            ),
                            username,
                            ft.Container(height=10),
                            
                            #Greet Me button
                            ft.Container(
                                padding=ft.Padding(0, 20, 0, 0),
                                content=ft.Button(
                                    content="Greet Me.",
                                    bgcolor="#0084a8",
                                    color="#ffffff",
                                    width=page.width * 0.3,
                                    height=50,
                                    on_click=go_to_greeting,
                                ),
                            ),  
                        ]
                    ),
                )
            ],
        ),
    )


    return ft.View(
        route="/",
        expand=True,
        controls=[
            body
        ]
    )
