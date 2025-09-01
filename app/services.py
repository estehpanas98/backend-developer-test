from .database import db_session
from .models import Review, Score, Goal, Employee, ReviewCycle
from sqlalchemy.sql import func
from sqlalchemy import desc
import statistics

WEIGHTS = {
    'manager': 0.50,
    'self': 0.30,
    'peer': 0.20
}


def calculate_final_score(employee_id, cycle_id):
    reviews = db_session.query(Review).filter_by(
        employee_id=employee_id,
        cycle_id=cycle_id,
        status='submitted'
    ).all()

    if not reviews:
        return 0.0

    scores_by_type = {'manager': [], 'self': [], 'peer': []}

    for review in reviews:
        avg_score_for_review = db_session.query(func.avg(Score.score))\
            .filter_by(review_id=review.id).scalar()

        if avg_score_for_review is not None:
            scores_by_type[review.review_type].append(
                float(avg_score_for_review))

    avg_manager_score = statistics.mean(
        scores_by_type['manager']) if scores_by_type['manager'] else 0
    avg_self_score = statistics.mean(
        scores_by_type['self']) if scores_by_type['self'] else 0
    avg_peer_score = statistics.mean(
        scores_by_type['peer']) if scores_by_type['peer'] else 0

    final_score = (
        (avg_manager_score * WEIGHTS['manager']) +
        (avg_self_score * WEIGHTS['self']) +
        (avg_peer_score * WEIGHTS['peer'])
    )

    return round(final_score, 2)


def get_performance_trend(employee_id, num_cycles=3):
    last_cycles = db_session.query(ReviewCycle).filter_by(status='closed')\
        .order_by(desc(ReviewCycle.end_date)).limit(num_cycles).all()

    if not last_cycles:
        return []

    trend_data = []
    for cycle in reversed(last_cycles):
        score = calculate_final_score(employee_id, cycle.id)
        trend_data.append({
            "cycle_name": cycle.name,
            "cycle_id": cycle.id,
            "final_score": score
        })

    return trend_data


def identify_outliers(department):
    latest_cycle = db_session.query(ReviewCycle).filter_by(status='closed')\
        .order_by(desc(ReviewCycle.end_date)).first()

    if not latest_cycle:
        return {"error": "No closed review cycle found."}

    employees_in_dept = db_session.query(Employee).filter_by(
        department=department, is_deleted=False).all()

    employee_scores = []
    for emp in employees_in_dept:
        score = calculate_final_score(emp.id, latest_cycle.id)
        if score > 0:
            employee_scores.append(
                {"employee_id": emp.id, "name": emp.name, "score": score})

    if len(employee_scores) < 2:
        return {"message": "Not enough data to calculate outliers.", "outliers": []}

    scores_list = [es['score'] for es in employee_scores]

    mean_score = statistics.mean(scores_list)
    stdev_score = statistics.stdev(scores_list)

    upper_bound = mean_score + (1.5 * stdev_score)
    lower_bound = mean_score - (1.5 * stdev_score)

    outliers = {"high_performers": [], "low_performers": []}

    for emp_score in employee_scores:
        if emp_score['score'] > upper_bound:
            outliers["high_performers"].append(emp_score)
        elif emp_score['score'] < lower_bound:
            outliers["low_performers"].append(emp_score)

    return {
        "department": department, "cycle_name": latest_cycle.name,
        "mean_score": round(mean_score, 2), "std_dev": round(stdev_score, 2),
        "outliers": outliers
    }


def calculate_goal_achievement(employee_id, cycle_id):
    goals = db_session.query(Goal).filter_by(
        employee_id=employee_id, cycle_id=cycle_id).all()
    if not goals:
        return 0.0

    total_progress = sum(goal.progress for goal in goals)
    achievement_percentage = total_progress / len(goals)

    return round(achievement_percentage, 2)
