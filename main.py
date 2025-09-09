import flet as ft 

# Página principal 
def main(page: ft.Page):
    page.title = "Conversor de temperatura"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.padding = 50

    # Campos de entrada
    input_c = ft.TextField(label="Celsius", width=300)
    input_f = ft.TextField(label="Fahrenheit", width=300)
    resultado = ft.Text(value="", size=18, color="white")  

    # Função de conversão de temperatura Celsius para Fahrenheit
    def c_to_f(e):
        try:
            celsius = float(input_c.value)
            fahrenheit = celsius * 1.8 + 32
            resultado.value = f"{celsius}°C = {fahrenheit:.2f}°F"
        except:
            resultado.value = "Digite um número válido!"
        page.update()

    # Função de conversão de temperatura Fahrenheit para Celsius
    def f_to_c(e):
        try:
            fahrenheit = float(input_f.value)
            celsius = (fahrenheit - 32) / 1.8
            resultado.value = f"{fahrenheit}°F = {celsius:.2f}°C"
        except:
            resultado.value = "Digite um número válido!"
        page.update()

    # Botões
    btn_c_to_f = ft.ElevatedButton("Converter C → F", on_click=c_to_f, bgcolor="#34C759", color="white")
    btn_f_to_c = ft.ElevatedButton("Converter F → C", on_click=f_to_c, bgcolor="#007AFF", color="white")

    # Layout da interface
    conteudo = ft.Column(
        [
            ft.Text("Conversor de temperatura", size=27, color="white", weight=ft.FontWeight.BOLD),
            input_c,
            btn_c_to_f,
            ft.Divider(height=20, color="transparent"),  
            input_f,
            btn_f_to_c,
            ft.Divider(height=20, color="transparent"),
            resultado
        ],
        alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,  
        spacing=20
    )

   # Stack: fundo ocupa toda a tela
    stack = ft.Stack(
        expand=True,
        controls=[
            ft.Container(  # container do fundo
                expand=True,
                gradient=ft.LinearGradient(
                    begin=ft.alignment.top_left,
                    end=ft.alignment.bottom_right,
                    colors=["green", "blue", "yellow"]
                )
            ),
            ft.Container(  # conteúdo por cima do fundo
                expand=True,
                content=ft.Column(
                    [conteudo],
                    alignment=ft.MainAxisAlignment.CENTER,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER
                )
            )
        ]
    )

    page.add(stack)

ft.app(target=main, view=ft.WEB_BROWSER)