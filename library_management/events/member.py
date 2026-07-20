import frappe

def send_welcome_email(doc, method):
    frappe.msgprint("Welcome email hook executed")

    frappe.sendmail(
        recipients=[doc.email],
        subject="Welcome to ABC Library",
        message=f"""
        Hello {doc.member_name},

        Welcome to ABC Library!

        Happy Reading!
        """,now = True
    )