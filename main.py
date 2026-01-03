from fpdf import FPDF
import pandas as pd

FOOTER_FONT_SIZE = 8
TITLE_FONT_SIZE = 24
DARK_GRAY = (51, 51, 51)
LIGHT_GRAY = (160, 160, 160)
LINE_BREAKS_BEFORE_FOOTER = 27


def create_header(pdf_file, header_text):
    pdf_file.set_font(family='Times', style='B', size=TITLE_FONT_SIZE)
    pdf_file.set_text_color(*DARK_GRAY)
    pdf_file.cell(w=0, h=1, text=header_text, align='C', border='B')


def create_footer(pdf_file: FPDF, footer_text):
    pdf_file.ln(LINE_BREAKS_BEFORE_FOOTER)
    pdf_file.set_font(family='Times', style='I', size=FOOTER_FONT_SIZE)
    pdf_file.set_text_color(*LIGHT_GRAY)
    pdf_file.cell(w=0, h=0.5, text=footer_text, align='R')


df = pd.read_csv("topics.csv")
pdf = FPDF(orientation='P', unit='cm', format='A4')
pdf.set_auto_page_break(auto=False, margin=0)

for ind, row in df.iterrows():
    pdf.add_page()
    create_header(pdf, row['Topic'])
    create_footer(pdf, row['Topic'])

    for i in range(row['Pages'] - 1):
        pdf.add_page()
        create_footer(pdf, row['Topic'])

pdf.output("output.pdf")