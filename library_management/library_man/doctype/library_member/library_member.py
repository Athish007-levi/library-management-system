# Copyright (c) 2026, Tisoft and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class Librarymember(Document):
	pass


def after_insert(self):
     frappe.sendmail(
        recipients=[self.email],
        subject="Welcome to ABC Library",
        message=f"""
        Hello {self.member_name},

        Welcome to ABC Library!

        Your membership has been created successfully.

        Happy Reading!
        """
    )