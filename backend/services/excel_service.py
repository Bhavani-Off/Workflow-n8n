
import os
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill, Alignment

FILE_PATH = os.path.join(
    os.path.dirname(os.path.dirname(__file__)),
    "support_tickets.xlsx"
)

HEADERS = [
    "Ticket_id",
    "Employee Name",
    "Email",
    "Department",
    "Issue",
    "Category",
    "Priority",
    "Sentiment",
    "AI Response",
    "Decision",
    "Status"
]


def save_ticket(ticket):

    if os.path.exists(FILE_PATH):
        workbook = load_workbook(FILE_PATH)
        sheet = workbook.active

        # Add headers if the Excel file is empty
        if sheet.max_row == 1 and sheet.cell(1, 1).value is None:
            sheet.append(HEADERS)

    else:
        workbook = Workbook()
        sheet = workbook.active
        sheet.title = "Support Tickets"
        sheet.append(HEADERS)

        for cell in sheet[1]:
            cell.font = Font(bold=True, color="FFFFFF")
            cell.fill = PatternFill(
                start_color="4F46E5",
                end_color="4F46E5",
                fill_type="solid"
            )
            cell.alignment = Alignment(horizontal="center")

    sheet.append([
        ticket.get("ticket_id", ""),
        ticket.get("employee_name", ""),
        ticket.get("email", ""),
        ticket.get("department", ""),
        ticket.get("issue", ""),
        ticket.get("category", ""),
        ticket.get("priority", ""),
        ticket.get("sentiment", ""),
        ticket.get("response", ""),
        ticket.get("decision", ""),
        ticket.get("status", "")
    ])

    workbook.save(FILE_PATH)

    return "Ticket saved successfully"
