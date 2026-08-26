from tkinter import *

# -------------
# Variables globales 
# -------------

BASE = 460
ALTURA = 220

# -------------
# ventana principal
#--------------

ventana_principal = Tk()
ventana_principal.title("Grafica 3D")
ventana_principal.resizable(False, False)
ventana_principal.config(bg="green")
ventana_principal.geometry("500x500") 

# ---frame de graficacion---

frame_graficacion = Frame(ventana_principal)
frame_graficacion.config(bg="blue", width=480, height=240)
frame_graficacion.place(x=10, y=10)

# ---------------------------
# lienzo de frame_graficacion
# ---------------------------

C= Canvas(frame_graficacion, width=BASE, height=ALTURA)
C.config(bg="black")
C.place(x=10, y=10)

# ------------
# lineas rectas
#--------------

linea_1 = C.create_line(BASE/2, ALTURA/2, BASE, 0, fill="red", width=2)
linea_2 = C.create_line(0, 0, BASE/2, ALTURA/2, fill="green", width=2)
linea_3 = C.create_line(0, ALTURA, BASE/2, ALTURA/2, fill="yellow", width=2)
linea_4 = C.create_line(BASE, ALTURA, BASE/2, ALTURA/2, fill="blue", width=2)

# textgo

texto_1 = C.create_text(BASE/4, ALTURA/4, anchor="center", text="Daniel Hernández", font=("Arial", "20", "bold"), fill="blue", activefill="red")

# -----rectangulos------

rectangulo_1 = C.create_rectangle(BASE/2, ALTURA/2, BASE, ALTURA, fill="pink", outline="blue" )

# -----poligonos-----

poligono_1 = C.create_polygon(0, 0, BASE/2, ALTURA/2, 0, ALTURA, fill="red", outline="red")

# -----circulos-----

circulo_1 = C.create_oval(BASE/2 - 50, ALTURA/2 - 50, BASE/2 + 50, ALTURA/2 + 50, fill="orange", outline="green")

# -----arcos----- 

arcos_1 = C.create_arc(BASE/2 - 30, ALTURA/2 - 30, BASE/2 + 30, ALTURA/2 + 30, start= 30, extent= 300, fill="black")

# ---------------------------
# desplegar ventana principal
# ---------------------------

ventana_principal.mainloop()