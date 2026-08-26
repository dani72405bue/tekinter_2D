from tkinter import *

# variables globales 
BASE = 460
ALTURA = 600

# ventana principal
ventana_principal = Tk()
ventana_principal.title("Mi robotcito - texto")
ventana_principal.resizable(False, False)
ventana_principal.config(bg="green")

# frame de graficacion 
frame_graficacion = Frame(ventana_principal)
frame_graficacion.config(bg="white", width=480, height=610)
frame_graficacion.pack(fill=BOTH, padx=10, pady=10)

# creacion canvas
C = Canvas(frame_graficacion, width=BASE, height=ALTURA)
C.place(x=10, y=10) 

cabeza = C.create_rectangle(BASE/2 - 90, ALTURA/2 - 210, BASE/2 +90, ALTURA/2 - 80,
 fill="gray", outline="black")

grieta_detalle = C.create_line(BASE/2, ALTURA/2 -210, BASE/2, ALTURA -245, fill="black", width=3 )

ojo_1= C.create_oval(BASE/2 - 65, ALTURA/2 - 180, BASE/2 - 25, ALTURA/2 -140, 
fill="blue", outline="black")

ojo_2= C.create_oval(BASE/2 + 25, ALTURA/2 -180, BASE/2 + 65, ALTURA/2 - 140,
 fill="blue", outline="black")

boca_ = C.create_rectangle(BASE/2 - 50, ALTURA/2 -120, BASE/2 +50, ALTURA/2 -100,
 fill="black")

cuerpo= C.create_rectangle(BASE/2 - 70, ALTURA/2 -80, BASE/2 + 70, ALTURA/2 + 100,
 fill="yellow", outline="black")

braz_izq= C.create_rectangle(BASE/2 - 120, ALTURA/2 -60, BASE/2 - 70, ALTURA/2 +70,
 fill="orange", outline="black")

braz_der= C.create_rectangle(BASE/2 + 70, ALTURA/2 -60,BASE/2 +120, ALTURA/2 +70,
fill="orange", outline="black")

man_izq = C.create_oval(BASE/2 -130, ALTURA/2 +60, BASE/2 -70, ALTURA/2 +100,
 fill="red", outline="black")

man_der = C.create_oval(BASE/2 +70, ALTURA/2 +60, BASE/2 +130, ALTURA/2 +100,
 fill="red", outline="black")

pierna_izq = C.create_rectangle(BASE/2 -55, ALTURA/2 +100, BASE/2 -10, ALTURA,
 fill="gray", outline="black")

pierna_der = C.create_rectangle(BASE/2 +10, ALTURA/2 +100, BASE/2 +55, ALTURA,
 fill="gray", outline="black")

pie_izq = C.create_rectangle(BASE/2 -70, ALTURA -20, BASE/2 -5, ALTURA,
 fill="black", outline="black")

pie_der = C.create_rectangle(BASE/2 +5, ALTURA -20, BASE/2 +70, ALTURA,
 fill="black", outline="black")


texto_1 = C.create_text(BASE/2, ALTURA/2 +200, anchor="center", text= "Daniel Hernández", font=("Arial", "30", "bold"), fill="blue", activefill="red")
texto_2 = C.create_text(BASE/2, ALTURA/9, anchor="center", text="Danimaxi 2.0", font=("Arial", "20", "bold"), fill="blue", activefill="red")

ventana_principal.mainloop()