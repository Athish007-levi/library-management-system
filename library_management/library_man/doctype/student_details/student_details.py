# Copyright (c) 2026, Tisoft and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class Studentdetails(Document):
	def validate(self):
		self.balance_fees = self.total_fees - self.paid_fees
		if self.balance_fees == 0:
			self.status = "paid"
		elif self.balance_fees == self.total_fees:
			self.status = "Not paid fully"
		else :
			self.status = "Partially paid"




	
      
