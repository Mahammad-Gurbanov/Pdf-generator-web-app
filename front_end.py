import streamlit as st
import pandas as pd
import backend


TXT_BEFORE_BULLET_POINTS = """
This is a web app for generating PDF files from Csv or Excel files. The app 
generates a PDF file by having a page with a header and a number of blank pages
specified in *Pages* column. The submitted Excel/Csv file must contain two fields 
named **Header** and **Pages**.
"""
BULLET_POINTS = """
- *Header* ->  Specifies the title shown only on the first page of a section.
- *Pages* -> Specifies the total number of pages generated for that header, 
including the header page itself.
"""
TXT_AFTER_BULLET_POINTS = """
Any additional pages beyond the first are generated as blank pages(without the header). 
Each page will have a small footer as it's respective header name.
**Important:** Each header file can have at most **15 pages**. If more than 15 pages
are required, please split the content into multiple headers. Total number of 
required PDF pages *shouldn't exceed 200 pages*. If it does please consider 
creating multiple PDF files.
"""


def create_df(file_obj):
    """ Creates a df object out of a .csv or .xlsx file."""
    if file_obj.name.endswith(".csv"):
        df = pd.read_csv(file_obj)
    elif file_obj.name.endswith(".xlsx"):
        df = pd.read_excel(file_obj)
    else:
        raise Exception()
    return df


def validate_data(df_local):
    """
    Validates the data frame, by checking if it satisfies the necessary
    conditions. If it doesn't, shows and adequate error message to the user and
    stops program execution.
    """
    if not backend.has_required_columns(df_local):
        st.error("The file does not contain the required fields of "
                 "\"Header\" and \"Pages\".")
        st.stop()

    if not backend.sections_within_page_limit(df_local):
        st.error("A section can not contain more than 15 pages.")
        st.stop()

    if not backend.has_valid_page_count(df_local):
        st.error("The file can not contain more than 200 pages.")
        st.stop()



st.title("PDF Generator")
st.write(TXT_BEFORE_BULLET_POINTS)
st.write(BULLET_POINTS)
st.write(TXT_AFTER_BULLET_POINTS)

col1, col2 = st.columns(2, gap="medium")
with col1:
    st.image("images_to_display/with_lines.png",
         width=300, caption="with lines")
with col2:
    st.image("images_to_display/without_lines.png",
         width=300, caption="without lines")

user_selection = st.radio(label="Select the type of PDF file you would like to see",
                          options=["With Lines", "Without Lines"], index=None)
if user_selection:
    file_to_parse = st.file_uploader(label="Select file to upload",
                                     type=["xlsx", "csv"])

    if file_to_parse:
        df = create_df(file_to_parse)

        validate_data(df)

        if user_selection == "With Lines":
            pdf_file = backend.generate_pdf_with_lines(df)
        else:
            pdf_file = backend.generate_pdf_without_lines(df)

        st.download_button(label="Download the PDF file",
                        file_name="Result.pdf", data=bytes(pdf_file.output()))
