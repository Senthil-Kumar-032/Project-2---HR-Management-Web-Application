import openpyxl

def get_login_data(file_path):
    # Read login data from Excel
    workbook = openpyxl.load_workbook(file_path)
    sheet = workbook.active

    data = []
    for row in sheet.iter_rows(min_row=2, values_only=True):
        # Extract username (Column F) and password (Column G)
        username = row[5]
        password = row[6]
        data.append((username, password))

    return data


def write_result(file_path, row_num, result):
    # Write test result into Excel (Column H)
    workbook = openpyxl.load_workbook(file_path)
    sheet = workbook.active

    sheet.cell(row=row_num, column=8).value = result

    workbook.save(file_path)