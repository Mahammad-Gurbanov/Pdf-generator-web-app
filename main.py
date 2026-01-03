from fpdf import FPDF
import pandas as pd

TITLE_FONT_SIZE = 24
line_y_coordinate = 20

df = pd.read_csv("topics.csv")

pdf = FPDF(orientation='P', unit='cm', format='A4')

for ind, row in df.iterrows():
    pdf.add_page()
    pdf.set_font(family='Times', style='B', size=TITLE_FONT_SIZE)
    pdf.set_text_color(51, 51, 51) # rgb value of gray color
    pdf.cell(w=0, h=1, text=row['Topic'], align='C', border='B')
    for i in range(row['Pages'] - 1):
        pdf.add_page()

pdf.output("output.pdf")