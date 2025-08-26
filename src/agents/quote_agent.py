from ..tools.pdf import generate_quotation_pdf
import os

def build_quote(flight, hotel, customer):
    out = os.path.abspath("quotation.pdf")
    return generate_quotation_pdf(out, customer, flight, hotel)
