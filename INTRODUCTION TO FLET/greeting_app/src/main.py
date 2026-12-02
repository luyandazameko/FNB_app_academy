import flet as ft

def main(page: ft.Page):
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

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
    

    
    def back_button_clicked(e):
            page.clean()
            page.add(body)
    

    def greet_me_clicked(e):
        #check if the username is not empty
        user = username.value.strip()
        if not username.value.strip():
            username.helper="Full Name cannot be empty"
            page.update()
            return
        else:
            username.helper=None
            page.update()
            page.clean()
            page.add(
                ft.Container(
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
                                                on_click=back_button_clicked,
                                            ),
                                        ),
                                        ft.Container(
                                            padding=ft.Padding(0, 0, 0, 20),
                                            content=ft.Text(
                                                f"Hello, {username.value.strip()}!",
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
            )

              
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
                                    on_click=greet_me_clicked,
                                ),
                            ),  
                        ]
                    ),
                )
            ],
        ),
    )
    page.add(body)
if __name__ == "__main__":
    ft.run(main)
