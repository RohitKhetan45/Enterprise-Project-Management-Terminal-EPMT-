def generate_report(proj_data):
    project_id = input("\nEnter Project ID to Analyze: ").strip().upper()

    if project_id in proj_data:
        project = proj_data[project_id]
        log = project["activity_log"]
        
        # Calculate a "Complexity Score" based on log length and specific keywords
        # (Replacing the biological "Instability Index" with a business metric)
        word_count = len(log.split())
        complexity_score = min(100, (word_count * 2)) 

        print("\n" + "📊 PROJECT ANALYTICS DASHBOARD " + "-" * 20)
        print(f"🆔 Project ID:      {project_id}")
        print(f"🏢 Department:      {project['department']}")
        print(f"📈 Version:         v{project['version']}")
        print(f"📝 Activity Log:    {log}")
        print(f"⚡ Complexity Index: {complexity_score:.1f}%")
        print("-" * 45)
    else:
        print("❌ No data found for that Project ID.")
