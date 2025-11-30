from openpyxl import load_workbook
from docxtpl import DocxTemplate

# Path file
excel_path = r"D:\Mini Course Python Batch 3\Day 1\Project\data.xlsx"
template_path = r"D:\Mini Course Python Batch 3\Day 1\Project\invoice_new.docx"

# Membaca file Excel
wb = load_workbook(excel_path)
ws = wb.active

# Mengambil seluruh data sebagai list
data = list(ws.values)

# Buka template Word
template = DocxTemplate(template_path)

# Iterasi tiap baris kecuali header
for row in data[1:]:
    context = {
        "DATE":        row[0],
        "NAME":        row[1],
        "ADDRESS":     row[2],
        "ZIP_CODE":    row[3],
        "INVOICE":     row[4],
        "NOTE":        row[5],
        "Q_ONE":       row[6],
        "PRODUCT_ONE": row[7],
        "PRICE_ONE":   row[8],
        "TOTAL_ONE":   row[9],
        "Q_TWO":       row[10],
        "PRODUCT_TWO": row[11],
        "PRICE_TWO":   row[12],
        "TOTAL_TWO":   row[13],
        "SUB_TOTAL":   row[14],
        "TAX":         row[15],
        "HANDLING":    row[16],
        "TOTAL":       row[17],
    }

    # Load ulang template untuk setiap invoice
    doc = DocxTemplate(template_path)
    doc.render(context)

    # Nama file output
    output_filename = fr"D:\Mini Course Python Batch 3\Day 1\Project\Invoice PT ABC Bulan November ke-{row[4]}.docx"
    doc.save(output_filename)

print("SELESAI")
