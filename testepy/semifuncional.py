import ctypes
import tkinter as tk

def aplicar(r, g, b):
    rampa = (ctypes.c_ushort * 256 * 3)()
    for i in range(256):
        rampa[0][i] = int(i * 257 * r)
        rampa[1][i] = int(i * 257 * g)
        rampa[2][i] = int(i * 257 * b)
    hdc = ctypes.windll.user32.GetDC(0)
    ctypes.windll.gdi32.SetDeviceGammaRamp(hdc, ctypes.byref(rampa))

def atualizar(_=None):
    aplicar(1.0, verde.get() / 100, azul.get() / 100)

def resetar():
    verde.set(100)
    azul.set(100)
    aplicar(1.0, 1.0, 1.0)

def fechar():
    aplicar(1.0, 1.0, 1.0)
    janela.destroy()

janela = tk.Tk()
janela.title("Night Shift")
janela.geometry("320x230")
janela.protocol("WM_DELETE_WINDOW", fechar)

tk.Label(janela, text="Verde (mais alto = mais amarelo)").pack(pady=(10, 0))
verde = tk.Scale(janela, from_=70, to=100, orient="horizontal",
                 length=260, command=atualizar)
verde.set(92)
verde.pack()

tk.Label(janela, text="Azul (mais baixo = mais quente)").pack(pady=(10, 0))
azul = tk.Scale(janela, from_=40, to=100, orient="horizontal",
                length=260, command=atualizar)
azul.set(65)
azul.pack()

tk.Button(janela, text="Desativar", command=resetar).pack(pady=10)

atualizar()
janela.mainloop()