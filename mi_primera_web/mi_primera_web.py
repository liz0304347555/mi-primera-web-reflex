import reflex as rx

class Estado(rx.State):
    mensaje: str = "¡Haz clic en el botón!"

    def cambiar_mensaje(self):
        self.mensaje = "¡Funciona! 🎉 Bienvenido a mi primera página web con Reflex"

def index():
    return rx.center(
        rx.vstack(
            rx.heading("Mi Primera Página Web", size="9"),
            rx.text("Bienvenido a esta aplicación creada con Reflex.", size="5"),
            rx.text(Estado.mensaje, size="4", color="blue"),
            rx.button(
                "Haz clic aquí",
                on_click=Estado.cambiar_mensaje,
                color_scheme="blue",
                size="3",
            ),
            spacing="5",
            align="center",
        )
    )

app = rx.App()
app.add_page(index)