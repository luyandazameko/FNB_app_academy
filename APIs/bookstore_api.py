import requests
API_URL = "https://6b0ade9ead1cde8121144f2a.mockapi.io/api/bookstore/books"

####GET all books from the API
def get_books():
    print("\nGET all books from the API:\n")
    try:

        getallbooks = requests.get(API_URL)
        getallbooks.raise_for_status()

        response = getallbooks.json()
        print("Status Code: ", getallbooks.status_code)
        print("Response: ", response)
    except requests.exceptions.HTTPError as httperror:
        print("HTTP Get Error: ", httperror)

    

###POST a 6th new book to the API

def add_book(book):
    print("\nAdding a new book to the API:\n")
    try:
        NewBook = requests.post(API_URL, json=book)
        NewBook.raise_for_status()
        print("Status Code: ", NewBook.status_code)
        print("Response: ", NewBook.json())
    except requests.exceptions.HTTPError as httperror:
        print("HTTP Post Error: ", httperror)

###PUT a request that replaces one existing book
def update_book(id, book):
    print("\nReplacing a book in the API:\n")
    try:
        replace = requests.put(f"{API_URL}/{id}", json=book)
        replace.raise_for_status()
        print("Status Code: ", replace.status_code)
        print("Response: ", replace.json())
    except requests.exceptions.HTTPError as httperror:
        print("HTTP Put Error: ", httperror)

###DELETE a book from the API
def delete_book(id):
    print("\nDeleting a book from the API:\n")
    try:
        deleteBook = requests.delete(f"{API_URL}/{id}")
        deleteBook.raise_for_status()
        print("Status Code: ", deleteBook.status_code)
        print("Response: ", deleteBook.json())
    except requests.exceptions.HTTPError as httperror:
        print("HTTP Delete Error: ", httperror)

# Calling the functions
get_books()

NewBook = {"id": "6",
            "title": "Animal Farm",
            "author": "George Orwell",
            "rating": "9"
            }

add_book(NewBook)

replaceBook = {"title": "The Hobbit",
                "author": "J.R.R. Tolkien",
                "rating": "6"
                }
update_book("4", replaceBook)

delete_book("5")