def set_book_status(doc, method):
    # Dynamically set status based on total quantity
    if (doc.total_quantity or 0) > 0:
        doc.status = "Available"
    else:
        doc.status = "Out of Stock"

