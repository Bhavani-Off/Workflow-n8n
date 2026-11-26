
from unittest import result

from fastapi import APIRouter, HTTPException

from schemas.ticket_schema import TicketRequest
from services.support_workflow import support_workflow
from services.excel_service import save_ticket
from services.email_service import (
    send_priority_email,
    send_customer_email
)
import uuid

router = APIRouter(
    prefix="/api/tickets",
    tags=["Customer Support Tickets"]
)


@router.post("/create")
def create_ticket(ticket: TicketRequest):

    try:
        # Generate unique ticket ID
        ticket_id = f"Jira-{uuid.uuid4().hex[:8].upper()}"

        # 1. Process ticket
        result = support_workflow.process_ticket(ticket.issue)

        analysis = result.get("analysis", {})

        priority = str(
            analysis.get("priority", "Medium")
        ).lower().strip()

        decision = result.get("decision", "")

        if decision not in ["AUTO_REPLY", "HUMAN_REVIEW"]:
            raise HTTPException(
                status_code=500,
                detail="Workflow did not return a final decision"
            )

        # 2. Save ticket in Excel first
        save_ticket({
             "ticket_id": ticket_id,
            "employee_name": ticket.employee_name,
            "email": ticket.email,
            "department": ticket.department,
            "issue": ticket.issue,
            "category": analysis.get("category", ""),
            "priority": priority,
            "sentiment": analysis.get("sentiment", ""),
            "response": result.get("response", ""),
            "decision": decision,
            "status": result.get(
                "status",
                "Pending Human Review"
                if decision == "HUMAN_REVIEW"
                else "Automatically Processed"
            )
        })

        # Add ticket ID to result
        result["ticket_id"] = ticket_id


        # 3. Customer email
        customer_email_status = "Not Required"

        try:
            send_customer_email(ticket, result)
            customer_email_status = "Sent"

        except Exception as error:
            print("Customer email error:", error)
            customer_email_status = "Failed"

        # 4. Support team email
        support_email_status = "Not Required"

        if decision == "HUMAN_REVIEW":

            try:
                send_priority_email(ticket, result)
                support_email_status = "Sent"

            except Exception as error:
                print("Support email error:", error)
                support_email_status = "Failed"

        # 5. API response
        return {
             "message": "Ticket created successfully",
            "ticket_id": ticket_id,
            "message": "Ticket processed successfully",
            "employee_name": ticket.employee_name,
            "email": ticket.email,
            "department": ticket.department,
            "analysis": analysis,
            "response": result.get("response"),
            "review": result.get("review"),
            "decision": decision,
            "status": result.get("status"),
            "excel_status": "Saved",
            "customer_email_status": customer_email_status,
            "support_email_status": support_email_status
        }

    except HTTPException:
        raise

    except Exception as error:

        print("Ticket processing error:", error)

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )
