import random
from src.storage import save_project_records

def get_valid_log_entry():
    """
    HELPER FUNCTION: Ensures the user doesn't enter empty logs.
    """
    while True:
        entry = input("Enter Activity Log / Note: ").strip()
        
        if len(entry) > 0:
            return entry
        print("❌ Error: Log entry cannot be empty. Please enter details.")

def initialize_project(proj_data):
    """Creates a new project profile with a unique ID and category."""
    print("\n--- 📂 Initialize New Project ---")

    project_id = input("Assign a unique Project ID (e.g., PROJ-101): ").strip().upper()
    
    if project_id in proj_data:
        print("❌ Error: A project with that ID already exists in the registry.")
        return

    while True:
        dept_code = input("Select Department - [M]arketing, [D]evelopment, or [H]R: ").strip().upper()
        if dept_code in ["M", "D", "H"]:
            mapping = {"M": "Marketing", "D": "Development", "H": "Human Resources"}
            department = mapping[dept_code]
            break
        print("❌ Invalid department code.")

    # Starts with a randomized 3-word seed description
    starting_keywords = random.choice(["Phase 1:", "Start:", "Init:"])
    initial_log = f"{starting_keywords} Project Launch."

    proj_data[project_id] = {
        "department": department,
        "activity_log": initial_log,
        "version": 1
    }

    save_project_records(proj_data)
    print(f"\n✨ Project '{project_id}' initialized successfully.")
    print(f"   Department: {department}")
    print(f"   Log: {initial_log}")

def log_activity(proj_data):
    """Appends new activity notes to the existing project log."""
    project_id = input("\nEnter Target Project ID: ").strip().upper()

    if project_id not in proj_data:
        print("❌ Target project not found in the active registry.")
        return

    print(f"Current Log: {proj_data[project_id]['activity_log']}")
    new_entry = get_valid_log_entry()

    # Strategy: Append new text to the existing log string
    proj_data[project_id]["activity_log"] += f" | {new_entry}"
    proj_data[project_id]["version"] += 1

    save_project_records(proj_data)
    print(f"📝 Activity Logged. Version {proj_data[project_id]['version']} saved.")
    print(f"Updated Log: {proj_data[project_id]['activity_log']}")

def delete_project(proj_data):
    """Archives/Deletes a project record permanently."""
    project_id = input("\nEnter Project ID to Delete: ").strip().upper()

    if project_id in proj_data:
        deleted_item = proj_data.pop(project_id)
        save_project_records(proj_data)
        print(f"🗑️  Project {project_id} ({deleted_item['department']}) has been removed from the database.")
    else:
        print("❌ Project ID does not exist.")
