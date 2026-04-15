import flet as ft

def main(page:ft.Page):
    page.title = "Pizza Builder"
    page.window.width = 600
    page.window.height = 700

    def toggle_pepperoni(e):
        pepperoni.visible = switchdelPepperoni.value
        page.update()

    def toggle_mushroom(e):
        mushroom.visible = switchdelmushroom.value
        page.update()

    def toggle_olives(e):
        olives.visible = switchdelosOlives.value
        page.update()

    basedelaPizza = ft.Image(src="images/base.png", width=400, height=400)

    pepperoni = ft.Image(src="images/Pepperoni.png", width=400, height=400,visible=False)

    mushroom = ft.Image( src="images/Mushroom.png",width=400,height=400, visible=False)

    olives = ft.Image(src="images/Olives.png",width=400,height=400, visible=False)


    stackdePizza = ft.Stack(width=400,height=400,controls=[basedelaPizza,pepperoni,mushroom,olives] )


    switchdelPepperoni = ft.Switch(label="Pepperoni", on_change=toggle_pepperoni)
    switchdelmushroom = ft.Switch(label="Mushrooms", on_change=toggle_mushroom)
    switchdelosOlives = ft.Switch(label="Olives", on_change=toggle_olives)


    page.add(ft.Column( [ft.Text("Construye tu pizza", size=30, weight="bold"), stackdePizza,switchdelPepperoni,switchdelmushroom, switchdelosOlives ],alignment=ft.MainAxisAlignment.CENTER, horizontal_alignment=ft.CrossAxisAlignment.CENTER ) )

ft.run(main)