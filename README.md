# Software Project Risk Predictor

A command-line tool that analyzes project metrics and predicts risk levels based on completion rate and delayed tasks.

## Features

- **Project Information Input**: Collect key project metrics including:
  - Project name
  - Number of team members
  - Total tasks and completed tasks
  - Days remaining
  - Number of delayed tasks

- **Risk Analysis**: Automatically calculates:
  - Completion percentage
  - Delayed task ratio
  - Risk level (LOW, MEDIUM, HIGH)

- **Risk Level Determination**:
  - **LOW RISK**: Completion ≥ 75% AND delayed tasks ≤ 10% of total
  - **MEDIUM RISK**: Completion 50-75% OR delayed tasks 10-20% of total
  - **HIGH RISK**: Completion < 50% OR delayed tasks > 20% of total

## Requirements

- Python 3.6 or higher

## Usage

Run the program from the command line:

```bash
python main.py
```

The program will prompt you to enter the following information:

1. **Enter project name**: Name of your project
2. **Enter number of team members**: Number of people on the team
3. **Enter total number of tasks**: Total tasks in the project
4. **Enter completed tasks**: Number of tasks already completed
5. **Enter days remaining**: Days left until project deadline
6. **Enter number of delayed tasks**: Number of tasks currently behind schedule

## Example Output

```
========================================
   SOFTWARE PROJECT RISK PREDICTOR
========================================

Enter project name: My Awesome Project
Enter number of team members: 5
Enter total number of tasks: 50
Enter completed tasks: 30
Enter days remaining: 15
Enter number of delayed tasks: 5

========== PROJECT DETAILS ==========
Project Name: My Awesome Project
Team Members: 5
Total Tasks: 50
Completed Tasks: 30
Days Remaining: 15
Delayed Tasks: 5

========== RISK ANALYSIS ==========
Completion Percentage: 60.00%
Delayed Task Ratio: 5/50
Risk Level: MEDIUM
=========================================
```

## Error Handling

The program includes built-in error handling for:
- Division by zero (if total tasks is 0)
- Invalid input types (non-numeric values will raise appropriate errors)

## Notes

- The risk analysis uses completion percentage and delayed task ratio to determine project health
- A project with low completion and/or high delay rate is considered high risk
- Use this tool regularly to monitor project health and take corrective actions as needed

## License

Open source - feel free to use and modify
