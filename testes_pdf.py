from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4

def teste_modelo_pdf():
    myCanvas = canvas.Canvas("Modelo pdf", pagesize=A4)
    width, height = A4

if __name__ == "__main__":
    teste_modelo_pdf()