print("========================================")
print("   SOFTWARE PROJECT RISK PREDICTOR")
print("========================================")

print()

project_name = input("Enter project name: ")
team_members = int(input("Enter number of team members: "))
total_tasks = int(input("Enter total number of tasks: "))
completed_tasks = int(input("Enter completed tasks: "))
days_remaining = int(input("Enter days remaining: "))
delayed_tasks = int(input("Enter number of delayed tasks: "))

print()
print("========== PROJECT DETAILS ==========")

print("Project Name:", project_name)
print("Team Members:", team_members)
print("Total Tasks:", total_tasks)
print("Completed Tasks:", completed_tasks)
print("Days Remaining:", days_remaining)
print("Delayed Tasks:", delayed_tasks)

# Calculate metrics with error handling
if total_tasks > 0:
    completion_percentage = (completed_tasks / total_tasks) * 100
else:
    completion_percentage = 0

print()
print("========== RISK ANALYSIS ==========")
print(f"Completion Percentage: {completion_percentage:.2f}%")
print(f"Delayed Task Ratio: {delayed_tasks}/{total_tasks}")

# Calculate risk level
risk_level = "LOW"
if completion_percentage < 50 or delayed_tasks > total_tasks * 0.2:
    risk_level = "HIGH"
elif completion_percentage < 75 or delayed_tasks > total_tasks * 0.1:
    risk_level = "MEDIUM"

print(f"Risk Level: {risk_level}")
print("=========================================")