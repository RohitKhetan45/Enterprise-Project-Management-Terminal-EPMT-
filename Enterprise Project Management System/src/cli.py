from src.storage import load_project_records
from src.manager import (
    initialize_project, 
    log_activity, 
    delete_project
)
from src.analytics import generate_report

def display_menu():
    print("\n" + "💼 " + "=" * 46 + " 💼")
    print("🖥️  ENTERPRISE PROJECT MANAGEMENT TERMINAL")
    print("=" * 50)
    print("1️⃣  Initialize New Project")
    print("2️⃣  Log Activity (Update Project Notes)")
    print("3️⃣  Delete Project (Remove from Database)")
    # Merge option removed
    print("4️⃣  Generate Analysis Report")
    print("5️⃣  Exit System")
    print("=" * 50)

def start_system_interface():
    """
    THE MAIN PROCESSING EXECUTION LOOP
    """
    while True:
        proj_data = load_project_records()
        display_menu()

        choice = input("Select Operation (1-5): ").strip()
        
        if choice == "1":
            initialize_project(proj_data)
        elif choice == "2":
            log_activity(proj_data)
        elif choice == "3":
            delete_project(proj_data)
        # Merge logic removed
        elif choice == "4":
            generate_report(proj_data)
        elif choice == "5":
            print("\n👋 System shutting down. Session saved. Goodbye.")
            break
        else:
            print("❌ Access Error: Invalid selection.")
