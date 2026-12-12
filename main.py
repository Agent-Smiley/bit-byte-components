import flet as ft
from components import login_dialog

def main(page):
    # page.add(input_field(
    #     label="email",
    #     placeholder="Labas rytas",
    #     type="PASSWORD",
    # )
    # )

    tekstas = ft.Text("labas")

    def forgotten(e):
        # tekstas.value = "Ate",
        # page.update()
        # print("Pressed forgot password")
        pass

    def prisijungus(e):
        pass


    page.add(
        login_dialog(
        "Welcome back",
        "sign in to continue",
        forgotten=forgotten,
        prisijungus=prisijungus,
        ),
        login_dialog(
        "Sveikas sugryzes",
        "sign in to continue",
        forgotten=forgotten,
        prisijungus=prisijungus,
        variant="secondary",
        )
    )


    pass


ft.run(main)