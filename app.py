from flask import Flask, request, render_template, send_file
from reportlab.lib.pagesizes import landscape, A4
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from datetime import datetime
import io

app = Flask(__name__)

def generate_certificate_pdf(name, college):
    width, height = landscape(A4)
    buffer = io.BytesIO()  # In-memory file
    c = canvas.Canvas(buffer, pagesize=(width, height))

    # Border
    c.setStrokeColorRGB(0.1, 0.1, 0.1)
    c.setLineWidth(3)
    c.rect(20 * mm, 20 * mm, width - 40 * mm, height - 40 * mm)

    # Title
    c.setFont("Helvetica-Bold", 36)
    c.drawCentredString(width / 2, height - 60 * mm, "Certificate of Achievement")

    # Name
    c.setFont("Helvetica-Bold", 28)
    c.drawCentredString(width / 2, height - 100 * mm, name)

    # College
    c.setFont("Helvetica", 18)
    c.drawCentredString(width / 2, height - 115 * mm, f"of {college}")

    # Body
    c.setFont("Helvetica", 14)
    c.drawCentredString(width / 2, height - 140 * mm, "has successfully completed the program with excellence.")

    # Date
    date_str = datetime.now().strftime("%d %B %Y")
    c.setFont("Helvetica-Oblique", 12)
    c.drawCentredString(width / 2, 40 * mm, f"Issued on {date_str}")

    c.showPage()
    c.save()
    buffer.seek(0)
    return buffer

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    data = request.get_json()
    name = data.get('name')
    college = data.get('college')

    if not name or not college:
        return "Name and College are required", 400

    pdf_buffer = generate_certificate_pdf(name, college)

    return send_file(
        pdf_buffer,
        mimetype='application/pdf',
        as_attachment=False,
        download_name=f"Certificate_{name.replace(' ', '_')}.pdf"
    )

if __name__ == "__main__":
    app.run(debug=True)
