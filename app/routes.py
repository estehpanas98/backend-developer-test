from flask import Blueprint, jsonify, request
from .database import db_session
from .models import Review, Score, Employee, Goal, ReviewCycle
from .services import get_performance_trend, identify_outliers
import datetime

main_bp = Blueprint('main', __name__)


@main_bp.route('/auth/login', methods=['POST'])
def login():
    data = request.get_json()
    if data.get("username") == "admin" and data.get("password") == "password":
        return jsonify({"message": "Login successful", "token": "mock-jwt-token"}), 200
    return jsonify({"error": "Invalid credentials"}), 401


@main_bp.route('/auth/logout', methods=['POST'])
def logout():
    return jsonify({"message": "Logout successful"}), 200


@main_bp.route('/reviews', methods=['POST'])
def create_review():
    data = request.get_json()
    required_fields = ['employee_id', 'reviewer_id',
                       'cycle_id', 'review_type', 'scores']
    if not all(field in data for field in required_fields):
        return jsonify({"error": "Missing required fields"}), 400

    try:
        new_review = Review(
            employee_id=data['employee_id'], reviewer_id=data['reviewer_id'],
            cycle_id=data['cycle_id'], review_type=data['review_type'], status='draft'
        )
        db_session.add(new_review)
        db_session.flush()

        for score_data in data['scores']:
            new_score = Score(
                review_id=new_review.id, criteria=score_data['criteria'],
                score=score_data['score'], comments=score_data.get(
                    'comments', '')
            )
            db_session.add(new_score)

        db_session.commit()
        return jsonify({"message": "Review created successfully", "review_id": new_review.id}), 201
    except Exception as e:
        db_session.rollback()
        return jsonify({"error": str(e)}), 500


@main_bp.route('/reviews/<int:review_id>/submit', methods=['PUT'])
def submit_review(review_id):
    review = db_session.get(Review, review_id)
    if not review:
        return jsonify({"error": "Review not found"}), 404

    review.status = 'submitted'
    review.submitted_date = datetime.datetime.utcnow()
    db_session.commit()
    return jsonify({"message": f"Review {review_id} submitted successfully"}), 200


@main_bp.route('/reviews/<int:review_id>', methods=['GET'])
def get_review_details(review_id):
    review = db_session.get(Review, review_id)
    if not review:
        return jsonify({"error": "Review not found"}), 404

    scores = [{"criteria": s.criteria, "score": s.score,
               "comments": s.comments} for s in review.scores]
    return jsonify({
        "id": review.id, "employee_id": review.employee_id, "reviewer_id": review.reviewer_id,
        "cycle_id": review.cycle_id, "review_type": review.review_type,
        "status": review.status, "submitted_date": review.submitted_date, "scores": scores
    }), 200


@main_bp.route('/employees/<int:employee_id>/reviews', methods=['GET'])
def get_employee_review_history(employee_id):
    reviews = db_session.query(Review).filter_by(
        employee_id=employee_id).order_by(Review.cycle_id.desc()).all()
    if not reviews:
        return jsonify([]), 200

    history = [{"review_id": r.id, "cycle_id": r.cycle_id, "review_type": r.review_type,
                "status": r.status, "reviewer_id": r.reviewer_id} for r in reviews]
    return jsonify(history), 200


@main_bp.route('/employees/<int:employee_id>/performance-trend', methods=['GET'])
def employee_performance_trend(employee_id):
    return jsonify(get_performance_trend(employee_id)), 200


@main_bp.route('/employees/<int:employee_id>/goals', methods=['GET'])
def get_employee_goals(employee_id):
    active_cycle = db_session.query(ReviewCycle).filter_by(
        status='active').order_by(ReviewCycle.end_date.desc()).first()
    if not active_cycle:
        return jsonify({"error": "No active review cycle found"}), 404

    goals = db_session.query(Goal).filter_by(
        employee_id=employee_id, cycle_id=active_cycle.id).all()
    goal_list = [{"id": g.id, "description": g.description,
                  "status": g.status, "progress": g.progress} for g in goals]
    return jsonify(goal_list), 200


@main_bp.route('/departments/<string:department_name>/summary', methods=['GET'])
def get_department_summary(department_name):
    return jsonify(identify_outliers(department_name)), 200
