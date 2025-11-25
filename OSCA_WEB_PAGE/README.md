# OSCA Web Application

This repository contains the source code for the OSCA web application, a Django-based project.

## Project Structure

-   `OSCA_WEB_APP/`: The core Django application containing models, views, and business logic.
-   `OSCA_WEB_PAGE/`: The main Django project folder containing settings and project-level configurations.
-   `templates/`: Contains the base HTML templates (mainframe) for the entire project.
-   `OSCA_WEB_APP/templates/`: Contains the specific HTML pages for the `OSCA_WEB_APP`.
-   `static/`: Stores all static files like CSS, JavaScript, and images.
-   `Updates/`: A directory for logging changes and updates to the project.
-   `manage.py`: The Django command-line utility for administrative tasks.

## Getting Started

Follow these instructions to set up and run the project on your local machine.

### Prerequisites

-   Python 3.x
-   Django

### Setup and Installation

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd OSCA_WEB_PAGE
    ```

2.  **Activate the Virtual Environment:**
    This project uses a virtual environment named `oscavenv`. Before running any commands, you must activate it.

    On Windows:
    ```bash
    oscavenv\\Scripts\\activate
    ```

    On macOS/Linux:
    ```bash
    source oscavenv/bin/activate
    ```

3.  **Apply Migrations:**
    Once the environment is activated, apply the database migrations:
    ```bash
    python manage.py migrate
    ```

4.  **Run the Development Server:**
    Start the Django development server:
    ```bash
    python manage.py runserver
    ```
    The application will be accessible at `http://127.0.0.1:8000/`.

5.  **Deactivating the Virtual Environment:**
    When you are finished working, you can deactivate the virtual environment:
    ```bash
    deactivate
    ```

## Project Notes

-   **Backup Schedule:** A weekly backup is performed every Saturday at 12 AM. Ensure your latest changes are committed before this time.
-   **Reporting Issues:** If you encounter an issue you cannot resolve, please notify the lead programmer immediately.
