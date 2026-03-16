def addBook(isbn):
    payload = {
        "name": "Postman Automation using Python",
        "isbn": isbn,
        "aisle": 1573,
        "author": "Nisha"  # any string is fine
    }
    return payload
