# 1. Import library yang dibutuhkan
import openpyxl
from docxtpl import DocxTemplate

# 2. Cek file excel dan sheet yang aktif
file_excel = "D:\Mini Course Python Batch 3\Day 1\Project\data.xlsx" # bisa diganti
load = openpyxl.load_workbook(file_excel, data_only=True)

sheet = load.active

# 3. Cek sheet
print(sheet)

# 4. Ambil value dalam sheet excel
get_value = list(sheet.values)
print(get_value)

# 5. Load template dokumen untuk di insert otomatis
file_doc = DocxTemplate("D:\Mini Course Python Batch 3\Day 1\Project\invoice_new.docx") # Bisa diganti
print(file_doc)

# 6. Iterasi data di excel dan masukkan key dari dokumen dengan value data di excel
for value in get_value[1:]:
    # Diganti
    file_doc.render({
        "DATE": value[0],
        "NAME": value[1],
        "ADDRESS": value[2],
        "ZIP_CODE": value[3],
        "INVOICE": value[4],
        "NOTE": value[5],
        "Q_ONE": value[6],
        "PRODUCT_ONE": value[7],
        "PRICE_ONE": value[8],
        "TOTAL_ONE": value[9],
        "Q_TWO": value[10],
        "PRODUCT_TWO": value[11],
        "PRICE_TWO": value[12],
        "TOTAL_TWO": value[13],
        "SUB_TOTAL": value[14],
        "TAX": value[15],
        "HANDLING": value[16],
        "TOTAL": value[17]
    })

    # 7. Simpan file dalam komputer: Ingat file tidak boleh sama namanya
    file_doc.name = f"Invoice PT ABC Bulan November ke-{value[4]}.docx"
    file_doc.save(file_doc.name)

print("SELESAI")





