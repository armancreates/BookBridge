## BookBridge ##

## Second-Hand Book Exchange Portal

BookBridge is a simple web application that helps users manage and explore second-hand books. Users can add books for sale, view book details, search for books, edit book information, and delete book listings.

The project is built using Python and Flask for the backend, SQLite for storing book details, and HTML, CSS, and JavaScript for the frontend.

## Features

- Add Books: Add a book with its name, price, condition, and seller name.
- Search Books: Search for books by title.
- View Book Details: View information about a book using a popup.
- Edit Listings: Update existing book information.
- Delete Listings: Remove a book listing with confirmation.
- Database Storage: Book details are stored in SQLite and remain available after refreshing the page.
- Responsive Design: A clean layout that adapts to smaller screens.

## Technologies Used

- Python — application logic
- Flask — web framework
- SQLite — database
- HTML — webpage structure
- CSS — styling and layout
- JavaScript — book search and popup interaction
- Jinja2 — dynamic HTML templates rendered by Flask

## Project Structure

BookBridge/
├── app.py
├── books.db
├── templates/
│   ├── index.html
│   └── edit.html
└── static/
    └── style.css

## How to Run the Project

1. Install Python

Install Python 3 on your computer if it is not already installed.

2. Open the project folder

Open a terminal in the "BookBridge" folder.

3. Install Flask

python -m pip install flask

4. Start the application

python app.py

5. Open BookBridge

Open your browser and visit:

http://127.0.0.1:5000

## Testing

The following features have been tested manually:

- Adding a new book
- Saving book information in SQLite
- Searching for a book by title
- Viewing book details in a popup
- Editing book information
- Deleting a book after confirmation
- Displaying the seller name
- Checking the page layout on different screen sizes

## Project Objective

The objective of BookBridge is to provide a simple platform for managing second-hand book listings. It demonstrates how a web application can combine a user interface, backend logic, and database storage.

## Future Improvements

- User registration and login
- Seller contact information
- Book categories and filters
- Book cover images
- A book exchange request system

## Project Information

Project Name: BookBridge
Project Type: Web Application
Purpose: Second-hand book listing and exchange portal