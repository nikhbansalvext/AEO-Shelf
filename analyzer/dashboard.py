import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import PatternFill, Border, Side

def export(results):
    df = pd.DataFrame(results)
    output_file = "reports/dashboardBedRockResults.xlsx"
    df.to_excel(
        output_file,
        index=False
    )

    wb = load_workbook(output_file)
    ws = wb.active

    # Cell colours
    GREEN = PatternFill(fill_type="solid", start_color="92D050", end_color="92D050")
    RED = PatternFill(fill_type="solid", start_color="FF6666", end_color="FF6666")
    AMBER = PatternFill(fill_type="solid", start_color="FFC000", end_color="FFC000")

    # Find the column numbers dynamically
    header = {}

    for cell in ws[1]:
        header[cell.value] = cell.column

    status_columns = [
        header["GPT Status"],
        header["Gemma Status"]
    ]

    #cell border properties
    thin_side = Side(border_style="thin", color="000000")
    cell_border = Border(top=thin_side, left=thin_side, right=thin_side, bottom=thin_side)
    for col in status_columns:
        for row in range(2, ws.max_row + 1):
            cell = ws.cell(row=row, column=col)
            cell.border= cell_border
            value = str(cell.value).upper()
            if value == "GREEN":
                cell.fill = GREEN
                cell.value = ""

            elif value == "RED":
                cell.fill = RED
                cell.value = ""

            elif value == "AMBER":
                cell.fill = AMBER
                cell.value = ""

    wb.save(output_file)
    print(df)