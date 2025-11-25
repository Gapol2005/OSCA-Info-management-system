# OSCA Web Page

This project is a web application designed to manage the Office for Senior Citizens Affairs (OSCA). It provides a platform for managing senior citizen data, handling complaints, making announcements, and printing IDs.

## Features

- **Dashboard:** A central hub for administrators to view key information and navigate the application.
- **Registration:** Manage different categories of registration for senior citizens.
- **Account Management:** Create, view, and manage user accounts with different permission levels.
- **Announcements:** Create and display announcements for senior citizens.
- **Archives:** Store and manage historical data and records.
- **Complaints:** A system for lodging and tracking complaints.
- **ID Printing:** A feature for printing official senior citizen identification cards.

## Getting Started

These instructions will get you a copy of the project up and running on your local machine for development and testing purposes.

### Prerequisites

- Python 3.x
- Django 3.x

### Installing

1. **Clone the repository:**
   ```sh
   git clone https://github.com/your-username/OSCA_WEB_PAGE.git
   ```
2. **Navigate to the project directory:**
   ```sh
   cd OSCA_WEB_PAGE
   ```
3. **Install the required packages:**
   > **Note:** There is no `requirements.txt` file, so you will need to install the dependencies manually. A good starting point would be:
   ```sh
   pip install Django
   ```
4. **Apply migrations:**
   ```sh
   python manage.py migrate
   ```
5. **Run the development server:**
   ```sh
   python manage.py runserver
   ```
   The application will be available at `http://127.0.0.1:8000/`.

## Project Structure

- `OSCA_WEB_APP/`: This is the core Django application, containing the models, views, and other logic for the OSCA system.
- `OSCA_WEB_PAGE/`: The main Django project directory, which includes the project-level settings, URLs, and WSGI configuration.
- `static/`: Contains all the static files such as CSS, JavaScript, and images.
- `templates/`: Contains the HTML templates for the web pages.
- `manage.py`: A command-line utility that lets you interact with this Django project in various ways.
- `db.sqlite3`: The default SQLite database file.
