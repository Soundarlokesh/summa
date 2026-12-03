llm_respones={
    "title": "llm_respons",
    "ticket_id":"TK123",
    "issue": "Payment failed",
    "priority": "High"
}

def get_llm_response(llm_respones):
    ticket_id = llm_respones.get("ticket_id")
    issue = llm_respones.get("issue")
    priority = llm_respones.get("priority")

    print (f"Ticket ID: {ticket_id}")
    print (f"Issue: {issue}")
    if priority == "High":
        print("This is a high priority issue. Please address it immediately.")

get_llm_response(llm_respones)        