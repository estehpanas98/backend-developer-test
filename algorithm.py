import statistics
import json


def analyze_performance_data(data):

    employees_data = data.get("employees", [])
    dept_averages = data.get("department_averages", {})

    output = {
        "high_performers": [],
        "at_risk": [],
        "underperformers": [],
        "goal_achievement_issues": [],
        "recommendations": []
    }

    department_stats = {}
    for dept in dept_averages.keys():
        all_dept_scores_last_q = [
            emp["quarterly_scores"][-1]
            for emp in employees_data
            if emp["department"] == dept and emp["quarterly_scores"]
        ]
        if len(all_dept_scores_last_q) > 1:
            department_stats[dept] = {
                "mean": statistics.mean(all_dept_scores_last_q),
                "stdev": statistics.stdev(all_dept_scores_last_q)
            }

    for emp in employees_data:
        emp_id = emp["employee_id"]
        dept = emp["department"]
        scores = emp["quarterly_scores"]
        goals = emp["goal_completion_rates"]

        dept_avg_scores = dept_averages.get(dept, [])

        if len(scores) == len(dept_avg_scores) and all(s > da for s, da in zip(scores, dept_avg_scores)):
            output["high_performers"].append({
                "employee_id": emp_id,
                "reason": "Consistently performing above department average."
            })

        for i in range(len(scores) - 1):
            if scores[i] > 0:
                decline = ((scores[i] - scores[i+1]) / scores[i])
                if decline > 0.15:
                    output["at_risk"].append({
                        "employee_id": emp_id,
                        "reason": f"{decline:.1%} performance decline from Q{i+1} to Q{i+2}.",
                        "confidence": 0.90
                    })
                    output["recommendations"].append({
                        "employee_id": emp_id,
                        "action": "Schedule performance improvement plan meeting",
                        "priority": "high"
                    })
                    break

        if dept in department_stats and scores:
            stats = department_stats[dept]
            if scores[-1] < (stats["mean"] - stats["stdev"]):
                output["underperformers"].append({
                    "employee_id": emp_id,
                    "reason": f"Last quarter score ({scores[-1]}) is >1 std dev below department mean ({stats['mean']:.2f})."
                })

        if goals and all(rate < 0.6 for rate in goals):
            output["goal_achievement_issues"].append({
                "employee_id": emp_id,
                "reason": "Consistently low goal completion rate (below 60%)."
            })

    return output


if __name__ == "__main__":
    sample_data = {
        "employees": [
            {
                "employee_id": 1,
                "name": "Alice Johnson",
                "department": "Engineering",
                "quarterly_scores": [8.5, 8.8, 8.6, 8.7],
                "goal_completion_rates": [0.9, 0.95, 0.88, 0.92]
            },
            {
                "employee_id": 2,
                "name": "Bob Williams",
                "department": "Engineering",
                "quarterly_scores": [8.0, 7.2, 6.5, 6.1],
                "goal_completion_rates": [0.8, 0.7, 0.65, 0.55]
            },
            {
                "employee_id": 3,
                "name": "Charlie Brown",
                "department": "Engineering",
                "quarterly_scores": [6.5, 6.8, 6.2, 5.5],
                "goal_completion_rates": [0.7, 0.6, 0.5, 0.45]
            }
        ],
        "department_averages": {
            "Engineering": [7.5, 7.8, 7.6, 7.4],
            "Marketing": [7.2, 7.3, 7.1, 7.0]
        }
    }

    result = analyze_performance_data(sample_data)

    print(json.dumps(result, indent=2))
