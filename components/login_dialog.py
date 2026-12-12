import flet as ft
from .inputs.input_field import input_field

#title, description, forgot, sign_in

def login_dialog(title, description, forgotten, prisijungus, variant="default"):
    # Login container
    return ft.Container(
        width=420,
        border=ft.Border.all(1, ft.Colors.OUTLINE_VARIANT if variant == "default" else ft.Colors.OUTLINE),
        bgcolor=ft.Colors.SURFACE if variant == "default" else ft.Colors.SURFACE_CONTAINER,
        border_radius=16,
        padding=32,
        content=ft.Column(
            spacing=20,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=
            [
                ft.Column(
                    # header
                            
                            
                    spacing=8,
                    controls=
                    [
                        #name
                        ft.Text(title, size = 26, weight = ft.FontWeight.BOLD),
                        #description
                        ft.Text(description, size = 14, color=ft.Colors.ON_SURFACE_VARIANT)
                    ]
                ),

                ft.Column(
                    #input fields
        
        
                    spacing=14,
                    horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
                    controls=
                    [
                        #email component
                        input_field("Email", "Email", type="EMAIL"),
                        # password component
                        input_field("Password", "Password", type="PASSWORD")
                    ]
                ),
                ft.Row(
                    # update password
                    [
                        #nuoroda
                        ft.TextButton("Forgot Password", on_click=forgotten)
                    ],
                    alignment=ft.MainAxisAlignment.END
                ),
                    #login button
                ft.FilledButton("Sign in", icon=ft.Icons.LOGIN, on_click=prisijungus, height=48),
                ft.Row(
                    # registracijos nuoroda
        
        
                    alignment=ft.MainAxisAlignment.CENTER,
                    spacing=8,
                    controls=
                    [
                        #text
                        ft.Text("Dont have an acc? "),
                        # link
                        ft.TextButton("Sign up")
                    ]
                )
            ]
        )
    )
    

    

    
        

    

    
    pass