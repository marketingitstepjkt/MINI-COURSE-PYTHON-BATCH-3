# 1. Import library yang dibutuhkan
import openpyxl
from docxtpl import DocxTemplate

# --- Fungsi Bantu ---

def clean(value):
    """Ubah None jadi string kosong."""
    return "" if value is None else value

def format_rupiah(value):
    """Format angka menjadi format rupiah: Rp. 1.000.000,-"""
    if value is None or value == "":
        return ""
    try:
        value = float(value)
        return f"Rp. {value:,.0f}".replace(",", ".") + ",-"
    except:
        return value  # Jika bukan angka, kembalikan apa adanya

def format_tax(value):
    """Ubah tax menjadi persentase. ex: 0.11 -> 11%"""
    if value is None or value == "":
        return ""
    try:
        return f"{float(value) * 100:.0f}%"
    except:
        return value


# 2. Cek file excel dan sheet yang aktif
file_excel = r"D:\Mini Course Python Batch 3\Day 1\Project\data.xlsx"
load = openpyxl.load_workbook(file_excel, data_only=True)

sheet = load.active

# 3. Cek sheet
print(sheet)

# 4. Ambil value dalam sheet excel
get_value = list(sheet.values)
print(get_value)

# 5. Load template dokumen
file_doc = DocxTemplate(r"D:\Mini Course Python Batch 3\Day 1\Project\invoice_new.docx")
print(file_doc)

# 6. Iterasi data untuk render template
for value in get_value[1:]:

    context = {
        # Data umum
        "DATE": clean(value[0]),
        "NAME": clean(value[1]),
        "ADDRESS": clean(value[2]),
        "ZIP_CODE": clean(value[3]),
        "INVOICE": clean(value[4]),
        "NOTE": clean(value[5]),

        # Produk 1
        "Q_ONE": clean(value[6]),
        "PRODUCT_ONE": clean(value[7]),
        "PRICE_ONE": format_rupiah(value[8]),
        "TOTAL_ONE": format_rupiah(value[9]),

        # Produk 2
        "Q_TWO": clean(value[10]),
        "PRODUCT_TWO": clean(value[11]),
        "PRICE_TWO": format_rupiah(value[12]),
        "TOTAL_TWO": format_rupiah(value[13]),

        # Total & pajak
        "SUB_TOTAL": format_rupiah(value[14]),
        "TAX": format_tax(value[15]),
        "HANDLING": format_rupiah(value[16]),
        "TOTAL": format_rupiah(value[17]),
    }

    file_doc.render(context)

    # 7. Simpan file dengan nama unik
    output_name = f"Invoice PT ABC Bulan November ke-{value[4]}.docx"
    file_doc.save(output_name)

print("SELESAI")
