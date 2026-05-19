# Enterprise Project Management System

This project is an Enterprise Project Management System designed to manage, analyze, and store project records efficiently.

# Features
- Project Initialization: Create new project records with unique IDs and department assignments (Marketing, Development, HR).
- Activity Logging: Append time-stamped style notes and updates to project logs automatically.
- Data Persistence: All data is automatically saved to a local JSON file, ensuring records persist between sessions.
- Project Analytics: Generate analysis reports that calculate a "Complexity Index" based on the volume of activity logs.
- Secure Deletion: Remove completed or cancelled projects from the active registry.
- Modular Architecture: Clean separation of concerns (Storage, Logic, UI) for easy maintenance.

## Project Structure

```
main.py
src/
    __init__.py
    analytics.py
    cli.py
    manager.py
    storage.py
data/
    project_records.json
```

- **main.py**: Entry point for the application.
- **src/**: Contains core modules:
  - `analytics.py`: Analytics and reporting functions.
  - `cli.py`: Command-line interface logic.
  - `manager.py`: Project management logic.
  - `storage.py`: Data storage and retrieval logic.
- **data/project_records.json**: Stores project records in JSON format.

## Getting Started

1. **Clone the repository**
2. **Install dependencies** (if any)
3. **Run the application**:
   ```bash
   python main.py
   ```
## How It Works

- Storage: The system uses a storage.py module to interact with data/project_records.json. If the file or folder doesn't exist, the system creates it automatically.
- Logic: The manager.py module handles the business rules, such as validating input (e.g., ensuring you don't create a project with an ID that already exists) and formatting the log strings.
- Analysis: The analytics.py module calculates the "Complexity Index" by analyzing the word count of the project's activity logs.

## Example Workflow

Select 1 to create WEB-101 in the Development department.
Select 2 to log "Database schema created" for WEB-101.
Select 2 to log "Frontend integration started" for WEB-101.
Select 4 to view the Analysis Report for WEB-101 and see the updated Complexity Index.
Select 5 to exit safely.

## Requirements
- Python 3.7+

## License
This project is open source and available for educational purposes.
