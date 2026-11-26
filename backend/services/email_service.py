
import os
import smtplib
from email.message import EmailMessage
from dotenv import load_dotenv
from html import escape

load_dotenv()


# =====================================================
# SUPPORT TEAM PRIORITY EMAIL
# =====================================================

def send_priority_email(ticket, result):

    sender = os.getenv("EMAIL_ADDRESS")
    password = os.getenv("EMAIL_APP_PASSWORD")
    receiver = os.getenv("SUPPORT_EMAIL")

    if not sender or not password or not receiver:
        raise RuntimeError("Email configuration is missing")

    analysis = result.get("analysis", {})

    ticket_id = escape(
        str(result.get("ticket_id", "N/A"))
    )

    priority = str(
        analysis.get("priority", "High")
    ).upper().strip()

    priority_config = {
        "CRITICAL": {
            "color": "#dc2626",
            "background": "#fef2f2",
            "label": "CRITICAL ALERT",
            "message": "Immediate attention required"
        },
        "HIGH": {
            "color": "#ea580c",
            "background": "#fff7ed",
            "label": "HIGH PRIORITY",
            "message": "High priority support review required"
        },
        "MEDIUM": {
            "color": "#ca8a04",
            "background": "#fefce8",
            "label": "MEDIUM PRIORITY",
            "message": "Support review required"
        },
        "LOW": {
            "color": "#16a34a",
            "background": "#f0fdf4",
            "label": "LOW PRIORITY",
            "message": "Standard support review required"
        }
    }

    config = priority_config.get(
        priority,
        priority_config["HIGH"]
    )

    priority_color = config["color"]
    priority_bg = config["background"]
    priority_label = config["label"]
    priority_message = config["message"]

    customer_name = escape(str(ticket.employee_name))
    customer_email = escape(str(ticket.email))
    department = escape(str(ticket.department))
    issue = escape(str(ticket.issue))

    category = escape(
        str(analysis.get("category", "N/A"))
    )

    sentiment = escape(
        str(analysis.get("sentiment", "N/A"))
    )

    ai_response = escape(
        str(result.get("response") or "Not available")
    ).replace("\n", "<br>")

    decision = escape(
        str(result.get("decision", "N/A"))
    )

    status = escape(
        str(result.get("status", "N/A"))
    )

    message = EmailMessage()

    message["Subject"] = (
        f"[{priority}] [Ticket: {ticket_id}] "
        f"Customer Support Alert - {ticket.employee_name}"
    )

    message["From"] = sender
    message["To"] = receiver

    # Plain text email
    message.set_content(f"""
CUSTOMER SUPPORT ALERT

Ticket ID: {result.get("ticket_id", "N/A")}

Priority: {priority}

Customer: {ticket.employee_name}
Email: {ticket.email}
Department: {ticket.department}

Issue:
{ticket.issue}

AI Analysis:
Category: {analysis.get("category", "N/A")}
Sentiment: {analysis.get("sentiment", "N/A")}

AI Generated Response:
{result.get("response", "Not available")}

Decision: {result.get("decision", "N/A")}
Status: {result.get("status", "N/A")}

{priority_message}

Please investigate this ticket.
""")

    # HTML email
    html_content = f"""
    <!DOCTYPE html>
    <html>
    <body style="
        margin:0;
        padding:25px 10px;
        background-color:#f1f5f9;
        font-family:Arial,Helvetica,sans-serif;
    ">

        <table width="100%" cellpadding="0" cellspacing="0"
            style="
                max-width:650px;
                margin:auto;
                background:#ffffff;
                border-radius:12px;
                overflow:hidden;
            ">

            <tr>
                <td style="
                    background:#1e293b;
                    padding:25px;
                    text-align:center;
                    color:#ffffff;
                ">
                    <h1 style="margin:0;font-size:24px;">
                        Customer Support Center
                    </h1>

                    <p style="margin:8px 0 0;color:#cbd5e1;">
                        AI Customer Support Automation
                    </p>
                </td>
            </tr>

            <tr>
                <td style="padding:25px 25px 10px;">
                    <div style="
                        background:{priority_bg};
                        border-left:5px solid {priority_color};
                        padding:18px;
                        border-radius:6px;
                    ">

                        <h2 style="
                            margin:0;
                            color:{priority_color};
                        ">
                            &#9888; {priority_label}
                        </h2>

                        <p style="
                            margin:8px 0 0;
                            color:#475569;
                        ">
                            {priority_message}
                        </p>

                    </div>

                    <!-- TICKET ID -->
                    <div style="
                        background:#eef2ff;
                        padding:12px 15px;
                        border-radius:6px;
                        margin-top:15px;
                        color:#3730a3;
                        font-size:14px;
                    ">
                        <b>Ticket ID:</b> {ticket_id}
                    </div>

                </td>
            </tr>

            <tr>
                <td style="padding:15px 25px;">

                    <h3 style="color:#1e293b;">
                        Customer Information
                    </h3>

                    <table width="100%" cellpadding="10"
                        style="
                            border-collapse:collapse;
                            font-size:14px;
                        ">

                        <tr style="background:#f8fafc;">
                            <td>Customer Name</td>
                            <td><b>{customer_name}</b></td>
                        </tr>

                        <tr>
                            <td>Email</td>
                            <td>{customer_email}</td>
                        </tr>

                        <tr style="background:#f8fafc;">
                            <td>Department</td>
                            <td><b>{department}</b></td>
                        </tr>

                        <tr>
                            <td>Category</td>
                            <td>{category}</td>
                        </tr>

                        <tr style="background:#f8fafc;">
                            <td>Priority</td>
                            <td style="color:{priority_color};">
                                <b>{priority}</b>
                            </td>
                        </tr>

                        <tr>
                            <td>Sentiment</td>
                            <td>{sentiment}</td>
                        </tr>

                    </table>

                </td>
            </tr>

            <tr>
                <td style="padding:10px 25px;">

                    <h3 style="color:#1e293b;">
                        Customer Issue
                    </h3>

                    <div style="
                        background:#f8fafc;
                        padding:15px;
                        border-radius:8px;
                        color:#334155;
                        font-size:14px;
                        line-height:1.7;
                    ">
                        {issue}
                    </div>

                </td>
            </tr>

            <tr>
                <td style="padding:10px 25px;">

                    <h3 style="color:#1e293b;">
                        AI Analysis
                    </h3>

                    <div style="
                        background:#eef2ff;
                        padding:15px;
                        border-radius:8px;
                        color:#334155;
                        font-size:14px;
                        line-height:1.7;
                    ">

                        <b>AI Generated Response:</b>

                        <p style="margin-bottom:0;">
                            {ai_response}
                        </p>

                    </div>

                </td>
            </tr>

            <tr>
                <td style="padding:15px 25px 25px;">

                    <div style="
                        background:{priority_bg};
                        padding:15px;
                        border-radius:8px;
                        border:1px solid {priority_color};
                    ">

                        <p style="
                            margin:0;
                            color:{priority_color};
                        ">
                            <b>Decision: {decision}</b>
                        </p>

                        <p style="
                            margin:8px 0 0;
                            color:#475569;
                        ">
                            Status: {status}
                        </p>

                    </div>

                </td>
            </tr>

            <tr>
                <td style="
                    background:#1e293b;
                    padding:18px;
                    text-align:center;
                    color:#cbd5e1;
                    font-size:12px;
                ">

                    Customer Support AI System

                    <br><br>

                    Automated notification - Please review this ticket.

                </td>
            </tr>

        </table>

    </body>
    </html>
    """

    message.add_alternative(
        html_content,
        subtype="html"
    )

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(sender, password)
        smtp.send_message(message)

    return True


# =====================================================
# CUSTOMER EMAIL - AUTO REPLY / HUMAN REVIEW
# =====================================================

def send_customer_email(ticket, result):

    sender = os.getenv("EMAIL_ADDRESS")
    password = os.getenv("EMAIL_APP_PASSWORD")
    receiver = ticket.email

    if not sender or not password or not receiver:
        raise RuntimeError(
            "Customer email configuration is missing"
        )

    decision = str(
        result.get("decision", "HUMAN_REVIEW")
    ).strip().upper()

    ticket_id = escape(
        str(result.get("ticket_id", "N/A"))
    )

    response = result.get(
        "response",
        "We have received your support request."
    )

    customer_name = escape(str(ticket.employee_name))

    # ---------------------------------------------
    # HUMAN REVIEW / ACKNOWLEDGMENT - ORANGE
    # ---------------------------------------------

    if decision == "HUMAN_REVIEW":

        subject = (
            f"[Ticket: {ticket_id}] "
            "Customer Support - Acknowledgment | Request Under Review"
        )

        heading = "Your Request Is Under Review"

        header_color = "#F3B268"

        status = "UNDER REVIEW"
        status_color = "#d97706"
        status_bg = "#fffbeb"

        customer_message = (
            "Thank you for contacting our Customer Support Team. "
            "We have successfully received your request. "
            "Our support team is currently reviewing the details "
            "and will contact you with an update as soon as possible."
        )

        info_title = "What happens next?"

        info_message = (
            "Our support team will carefully review your request. "
            "You will receive another email once there is an update "
            "regarding your issue."
        )

    # ---------------------------------------------
    # AUTO REPLY - GREEN
    # ---------------------------------------------

    else:

        subject = (
            f"[Ticket: {ticket_id}] "
            "Customer Support - Auto Reply | Response to Your Request"
        )

        heading = "We've Responded to Your Request"

        header_color = "#4DC28B"

        status = "RESPONSE PROVIDED"
        status_color = "#15803d"
        status_bg = "#f0fdf4"

        customer_message = str(response)

        info_title = "Need Further Assistance?"

        info_message = (
            "If you need additional assistance or have any questions "
            "regarding this response, please contact our support team. "
            "We are always happy to help."
        )

    safe_customer_message = escape(
        str(customer_message)
    ).replace("\n", "<br>")

    safe_info_message = escape(
        str(info_message)
    )

    message = EmailMessage()

    message["Subject"] = subject
    message["From"] = sender
    message["To"] = receiver

    # Plain text email
    message.set_content(f"""
Hello {ticket.employee_name},

Ticket ID: {result.get("ticket_id", "N/A")}

{heading}

{customer_message}

{info_title}

{info_message}

Regards,
Customer Support Team
""")

    # Professional HTML email
    html_content = f"""
    <!DOCTYPE html>
    <html>
    <body style="
        margin:0;
        padding:30px 15px;
        background-color:#f4f6fa;
        font-family:Arial,Helvetica,sans-serif;
    ">

        <table width="100%" cellpadding="0" cellspacing="0"
            style="max-width:620px;margin:auto;">

            <!-- HEADER -->
            <tr>
                <td style="
                    background:{header_color};
                    padding:28px;
                    text-align:center;
                    border-radius:10px 10px 0 0;
                ">
                    <h1 style="
                        margin:0;
                        color:#ffffff;
                        font-size:23px;
                        letter-spacing:0.5px;
                    ">
                        CUSTOMER SUPPORT
                    </h1>

                    <p style="
                        margin:8px 0 0;
                        color:#ffffff;
                        font-size:13px;
                    ">
                        We're here to help you
                    </p>
                </td>
            </tr>

            <!-- MAIN CONTENT -->
            <tr>
                <td style="
                    background:#ffffff;
                    padding:35px 30px;
                ">

                    <p style="
                        margin:0 0 12px;
                        color:#64748b;
                        font-size:14px;
                    ">
                        Hello {customer_name},
                    </p>

                    <h2 style="
                        margin:0 0 20px;
                        color:#172554;
                        font-size:23px;
                    ">
                        {heading}
                    </h2>

                    <!-- STATUS -->
                    <div style="
                        display:inline-block;
                        padding:9px 16px;
                        background:{status_bg};
                        border-radius:5px;
                        color:{status_color};
                        font-size:12px;
                        font-weight:bold;
                        letter-spacing:0.5px;
                    ">
                        {status}
                    </div>

                    <!-- TICKET ID -->
                    <div style="
                        margin-top:15px;
                        padding:12px 15px;
                        background:#f1f5f9;
                        border-radius:6px;
                        color:#334155;
                        font-size:14px;
                    ">
                        <b>Ticket ID:</b> {ticket_id}
                    </div>

                    <!-- RESPONSE -->
                    <p style="
                        color:#475569;
                        font-size:15px;
                        line-height:1.8;
                        margin-top:25px;
                    ">
                        {safe_customer_message}
                    </p>

                    <!-- ADDITIONAL INFORMATION -->
                    <div style="
                        margin-top:25px;
                        padding:20px;
                        background:#f8fafc;
                        border-left:4px solid {header_color};
                        border-radius:5px;
                    ">

                        <h3 style="
                            margin:0 0 10px;
                            color:#172554;
                            font-size:15px;
                        ">
                            {info_title}
                        </h3>

                        <p style="
                            margin:0;
                            color:#64748b;
                            font-size:14px;
                            line-height:1.7;
                        ">
                            {safe_info_message}
                        </p>

                    </div>

                    <!-- SIGNATURE -->
                    <p style="
                        margin-top:30px;
                        color:#475569;
                        font-size:14px;
                        line-height:1.7;
                    ">
                        Thank you for choosing our services.
                        <br><br>
                        Regards,<br>
                        <b style="color:#172554;">
                            Customer Support Team
                        </b>
                    </p>

                </td>
            </tr>

            <!-- FOOTER -->
            <tr>
                <td style="
                    background:#eaf0f8;
                    padding:22px;
                    text-align:center;
                    border-radius:0 0 10px 10px;
                ">

                    <p style="
                        margin:0;
                        color:#334155;
                        font-size:13px;
                        font-weight:bold;
                    ">
                        Customer Support Center
                    </p>

                    <p style="
                        margin:8px 0 0;
                        color:#94a3b8;
                        font-size:11px;
                        line-height:1.6;
                    ">
                        This is an automated notification.
                        Please do not reply directly to this email.
                    </p>

                    <p style="
                        margin:12px 0 0;
                        color:#94a3b8;
                        font-size:11px;
                    ">
                        © Customer Support System. All rights reserved.
                    </p>

                </td>
            </tr>

        </table>

    </body>
    </html>
    """

    message.add_alternative(
        html_content,
        subtype="html"
    )

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(sender, password)
        smtp.send_message(message)

    return True
