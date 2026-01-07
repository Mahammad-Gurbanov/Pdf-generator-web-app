from fpdf import FPDF
import pandas as pd


FOOTER_FONT_SIZE = 8
TITLE_FONT_SIZE = 24
DARK_GRAY = (51, 51, 51)
LIGHT_GRAY = (160, 160, 160)
LINE_BREAKS_BEFORE_FOOTER = 27
MAX_PAGES_PER_SECTION = 15
MAX_TOTAL_PAGES = 200
HEADER_FIELD = "Header"
PAGES_FIELD = "Pages"


def create_header(pdf_file, header_text):
    """ Creates a header with a header_text."""
    pdf_file.set_font(family="Times", style="B", size=TITLE_FONT_SIZE)
    pdf_file.set_text_color(*DARK_GRAY)
    pdf_file.cell(w=0, h=1, text=header_text, align="C", border="B")


def create_footer(pdf_file: FPDF, footer_text,
                  num_break_lines=LINE_BREAKS_BEFORE_FOOTER):
    """ Creates a footer, with a footer_txt."""
    pdf_file.ln(num_break_lines)
    pdf_file.set_font(family="Times", style="I", size=FOOTER_FONT_SIZE)
    pdf_file.set_text_color(*LIGHT_GRAY)
    pdf_file.cell(w=0, h=0.5, text=footer_text, align="R")


def create_lines(pdf_file: FPDF):
    """ Creates horizontal lines."""
    pdf_file.set_font(family="Times", style="B", size=TITLE_FONT_SIZE)
    pdf_file.set_text_color(*DARK_GRAY)
    for i in range(LINE_BREAKS_BEFORE_FOOTER - 1):
        pdf_file.cell(w=0, border="B", h=1)
        pdf_file.ln()


def sections_within_page_limit(df):
    """ Checks whether each section has more than allowed number of pages."""
    for idx, row in df.iterrows():
        if row[PAGES_FIELD] > MAX_PAGES_PER_SECTION:
            return False
    return True


def has_valid_page_count(df):
    """ Checks if the total page count is valid."""
    total_pages = sum(df[PAGES_FIELD])
    return total_pages <= MAX_TOTAL_PAGES


def has_required_columns(df):
    """ Checks whether the dataframe contains the required files."""
    return PAGES_FIELD in df.columns and HEADER_FIELD in df.columns


def generate_pdf_with_lines(df):
    """
     Generates PDF with horizontal lines, by orchestrating other functions.
    """
    pdf = FPDF(orientation="P", format="A4", unit="cm")
    pdf.set_auto_page_break(auto=False, margin=0)
    for idx, row in df.iterrows():
        pdf.add_page()
        create_header(pdf, row[HEADER_FIELD])
        create_lines(pdf)
        create_footer(pdf, row[HEADER_FIELD], num_break_lines=1)
        for i in range(row[PAGES_FIELD] - 1):
            pdf.add_page()
            create_lines(pdf)
            create_footer(pdf, row[HEADER_FIELD], num_break_lines=1)
    return pdf


def generate_pdf_without_lines(df):
    """
     Generates PDF without horizontal lines, by orchestrating other functions.
    """
    pdf = FPDF(orientation="P", format="A4", unit="cm")
    pdf.set_auto_page_break(auto=False, margin=0)
    for idx, row in df.iterrows():
        pdf.add_page()
        create_header(pdf, row[HEADER_FIELD])
        create_footer(pdf, row[HEADER_FIELD])
        for i in range(row[PAGES_FIELD] - 1):
            pdf.add_page()
            create_footer(pdf, row[HEADER_FIELD])
    return pdf


if __name__ == "__main__":
    # Area for testing new functions.
    pass
