import flet as ft

def main(page: ft.Page):
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    username = ft.TextField(
        hint_text="Username",
        text_style=ft.TextStyle(
            color="#0084a8",
        ),
        helper_style=ft.TextStyle(color = ft.Colors.RED),
        width=page.width * 0.5,
        border_color="#0084a8",
        border_radius=ft.BorderRadius.all(10),
        content_padding=ft.Padding(10, 10, 10, 10),
    )
    password = ft.TextField(
        hint_text="Password",
        password=True,
        can_reveal_password=True,
        text_style=ft.TextStyle(
            color="#0084a8",
        ),
        helper_style=ft.TextStyle(color = ft.Colors.RED),
        width=page.width * 0.5,
        border_color="#0084a8",
        focused_border_color="#0084a8",
        border_radius=ft.BorderRadius.all(10),
    )

    error_message = ft.Text(
        "Invalid username or password",
        color="#ff0000",
        size=15,
        weight=ft.FontWeight.BOLD,
        visible=False,
    )

    user = {"username": "user1", "password": "pass1"}

    def login_clicked(e):
        #check if the username is not empty
        if not username.value:
            username.helper="Username cannot be empty"
            username.update()
            return
        else:
            username.helper=None
            username.update()

        #check if the password is not empty
        if not password.value:
            password.helper="Password cannot be empty"
            password.update()
            return
        else:
            password.helper=None
            password.update()

        if username.value == user["username"] and password.value == user["password"]:
            error_message.visible = False
            error_message.update()
            page.clean()
            page.add(ft.Text("Welcome, " + username.value + "!"))
        else:
            error_message.visible = True
            error_message.update()
            
    def test_click(e):
        print("Hello")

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
                                    "Login",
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
                                        "Username",
                                        size=15,
                                        weight=ft.FontWeight.BOLD,
                                        color="#0084a8",
                                    )
                                ],
                            ),
                            username,
                            ft.Container(height=10),

                            #password field
                            ft.Row(
                                controls=[
                                    ft.Icon(
                                        icon=ft.Icons.LOCK,
                                        color="#0084a8",
                                    ),
                                ],
                            ),
                            password,

                            #Forgot password link and keep me logged in checkbox
                            ft.Row(
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                controls=[
                                    ft.Checkbox(
                                        label="Keep me logged in",
                                        value=False,
                                        label_style=ft.TextStyle(
                                            color="#0084a8",
                                        ),
                                    ),
                                    ft.Text(
                                        "Forgot password?",
                                        size=15,
                                        weight=ft.FontWeight.BOLD,
                                        color="#0084a8",
                                    ),
                                ],
                            ),

                            #error message
                            error_message,

                            #Login button
                            ft.Container(
                                padding=ft.Padding(0, 20, 0, 0),
                                content=ft.Button(
                                    content="Login",
                                    bgcolor="#0084a8",
                                    color="#ffffff",
                                    width=page.width * 0.3,
                                    height=50,
                                    on_click=login_clicked,
                                ),
                            ),

                            #Sign up link
                            ft.Container(
                                padding=ft.Padding(0,20,0,0),
                                alignment=ft.Alignment.CENTER,
                                content=ft.Row(
                                    alignment=ft.MainAxisAlignment.CENTER,
                                    controls=[
                                        ft.Text(
                                            "Don't have an account?",
                                            size=15,
                                            color="#0084a8",
                                        ),
                                        ft.GestureDetector(
                                            on_tap=test_click,
                                            content=ft.Text(
                                                "Sign up",
                                                size=15,
                                                weight=ft.FontWeight.BOLD,
                                                color="#0084a8",
                                            ),
                                        ),
                                    ],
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
