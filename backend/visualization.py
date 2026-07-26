"""Visualization routes — provides endpoints for pie and bar charts."""
from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from data_aggregation import (
    aggregate_session_pie,
    aggregate_session_bar,
    aggregate_session_summary,
)

visualization_bp = Blueprint("visualization", __name__)


# ********************************************************************
# Endpoint for Pie Chart Data
# ********************************************************************
@visualization_bp.route("/visualization/pie-chart/<session_id>", methods=["GET"])
@jwt_required()
def get_pie_chart(session_id):
    teacher_id = get_jwt_identity()
    data = aggregate_session_pie(session_id, teacher_id=teacher_id)
    if "error" in data:
        return jsonify(data), 400
    return jsonify(data), 200


# ********************************************************************
# Endpoint for Bar Chart Data
# ********************************************************************
@visualization_bp.route("/visualization/bar-chart/<session_id>", methods=["GET"])
@jwt_required()
def get_bar_chart(session_id):
    teacher_id = get_jwt_identity()
    data = aggregate_session_bar(session_id, teacher_id=teacher_id)
    if "error" in data:
        return jsonify(data), 400
    return jsonify(data), 200


# ********************************************************************
# Endpoint for Combined Visualization Summary
# ********************************************************************
@visualization_bp.route("/visualization/summary/<session_id>", methods=["GET"])
@jwt_required()
def get_visualization_summary(session_id):
    teacher_id = get_jwt_identity()
    data = aggregate_session_summary(session_id, teacher_id=teacher_id)
    if "error" in data:
        return jsonify(data), 400
    return jsonify(data), 200
