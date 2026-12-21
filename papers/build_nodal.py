"""Build the nodal quadric manuscript. Requires pdfLaTeX, ReportLab and pypdf."""
from io import BytesIO
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor


def main():
    here = Path(__file__).resolve().parent
    with TemporaryDirectory() as work:
        for _ in range(2):
            subprocess.run(["pdflatex", "-interaction=nonstopmode", "-no-shell-escape",
                            "-halt-on-error", "-output-directory="+work, "nodal-quadric.tex"],
                           cwd=here, check=True, stdout=subprocess.DEVNULL)
        reader = PdfReader(Path(work)/"nodal-quadric.pdf")
        writer = PdfWriter()
        writer.add_metadata({"/Title": "A nodal quadric section and the invariant Hodge line "
                                       "of the coefficient-ten sextic",
                             "/Author": "Nodal Sections Research"})
        for number, page in enumerate(reader.pages, 1):
            width, height = float(page.mediabox.width), float(page.mediabox.height)
            stream = BytesIO()
            pdf = Canvas(stream, pagesize=(width, height), invariant=1)
            pdf.setStrokeColor(HexColor("#BDD4D1"))
            pdf.setLineWidth(0.65)
            pdf.line(65, 50, width-65, 50)
            pdf.setFillColor(HexColor("#37635F"))
            pdf.setFont("Helvetica-Bold", 8)
            pdf.drawString(65, 35, "NODAL SECTIONS    /    COEFFICIENT TEN")
            pdf.setFont("Helvetica", 8)
            pdf.drawRightString(width-65, 35, "RESEARCH DRAFT     /     %02d   of   %02d" %
                                (number, len(reader.pages)))
            pdf.save()
            page.merge_page(PdfReader(stream).pages[0])
            writer.add_page(page).compress_content_streams()
        writer.write(here/"nodal-quadric.pdf")


if __name__ == "__main__":
    main()
