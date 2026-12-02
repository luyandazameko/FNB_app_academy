import flet as ft

count = 0



def main(page: ft.Page):
    page.title = "Counter"
    #page.bgcolor="black"

    counter = ft.Text(
        value=count,
        size=250,
        style=ft.TextStyle(
            color=ft.Colors.ORANGE,
        )
    )

    def add(e):
        global count
        count = count + 1
        counter.value = count
        counter.update()
        

    def minus(e):
        global count
        count = count - 1
        counter.value = count
        counter.update()

    def reset(e):
        global count
        count = 0
        counter.value = count
        counter.update()


    body = ft.Container(
        bgcolor=ft.Colors.BLACK,
        expand=True,
        height=page.height,
        width=page.width,
        content=ft.Column(
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Text(
                    value="Counter App",
                    size=50,
                    style=ft.TextStyle(
                        color=ft.Colors.WHITE,
                    )
                ),
                counter,
                ft.Row(
                    alignment=ft.MainAxisAlignment.CENTER,
                    controls=[
                        ft.Button(
                            bgcolor=ft.Colors.BLUE,
                            content=ft.Icon(
                                icon=ft.Icons.REMOVE,
                                size=30
                            ),
                            style=ft.ButtonStyle(shape=ft.CircleBorder(), padding=30),
                            on_click=minus
                        ),
                        ft.Button(
                            content=ft.Icon(
                                icon=ft.Icons.RESTORE,
                                color=ft.Colors.PINK,
                                size=30
                            ),
                            style=ft.ButtonStyle(shape=ft.StadiumBorder(), padding=20),
                            on_click=reset
                        ),
                        ft.Button(
                            bgcolor=ft.Colors.RED,
                            content=ft.Icon(
                                icon=ft.Icons.ADD,
                                size=30
                            ),
                            style=ft.ButtonStyle(shape=ft.CircleBorder(), padding=30),
                            on_click=add
                        ),
                    ]
                )
            ]
        )
    )

    page.add(body)



if __name__ == "__main__":
    ft.run(main)
