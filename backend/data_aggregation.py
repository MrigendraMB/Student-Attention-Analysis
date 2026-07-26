"""Data aggregation logic for video analysis results."""
from models import Result, FrameData, Session


def aggregate_session_pie(session_id: int | str, teacher_id: int = None) -> dict:
    """
    Returns aggregated pie chart data (percentages of Attentive, Partial, Inattentive).
    If session_id is 'all', aggregates across all completed sessions for the teacher.
    """
    if str(session_id).lower() == "all":
        if teacher_id is None:
            return {"error": "Teacher ID required for all sessions"}
        sessions = Session.query.filter_by(teacher_id=teacher_id, status="done").all()
        session_ids = [s.id for s in sessions]
        if not session_ids:
            return {
                "session_id": "all",
                "labels": ["Attentive", "Partial", "Inattentive"],
                "values": [0.0, 0.0, 0.0],
                "colors": ["#22c55e", "#f59e0b", "#ef4444"],
                "total_students": 0,
                "total_sessions": 0
            }
        results = Result.query.filter(Result.session_id.in_(session_ids)).all()
    else:
        results = Result.query.filter_by(session_id=int(session_id)).all()

    if not results:
        return {
            "session_id": session_id,
            "labels": ["Attentive", "Partial", "Inattentive"],
            "values": [0.0, 0.0, 0.0],
            "colors": ["#22c55e", "#f59e0b", "#ef4444"],
            "total_students": 0
        }

    total_attentive = sum(float(r.attentive_percent) for r in results)
    total_partial = sum(float(r.partial_percent) for r in results)
    total_inattentive = sum(float(r.inattentive_percent) for r in results)
    count = len(results)

    avg_attentive = round(total_attentive / count, 1)
    avg_partial = round(total_partial / count, 1)
    avg_inattentive = round(total_inattentive / count, 1)

    return {
        "session_id": session_id,
        "labels": ["Attentive", "Partial", "Inattentive"],
        "values": [avg_attentive, avg_partial, avg_inattentive],
        "colors": ["#22c55e", "#f59e0b", "#ef4444"],
        "total_students": count
    }


def aggregate_session_bar(session_id: int | str, teacher_id: int = None) -> dict:
    """
    Returns aggregated bar chart data.
    If session_id is a specific session, returns per-student attentive/partial/inattentive percentages.
    If session_id is 'all', returns per-session average attentive/partial/inattentive percentages.
    """
    if str(session_id).lower() == "all":
        if teacher_id is None:
            return {"error": "Teacher ID required for all sessions"}
        sessions = Session.query.filter_by(teacher_id=teacher_id, status="done").all()
        categories = []
        attentive_vals = []
        partial_vals = []
        inattentive_vals = []

        for s in sessions:
            results = Result.query.filter_by(session_id=s.id).all()
            if results:
                att_avg = round(sum(float(r.attentive_percent) for r in results) / len(results), 1)
                part_avg = round(sum(float(r.partial_percent) for r in results) / len(results), 1)
                inatt_avg = round(sum(float(r.inattentive_percent) for r in results) / len(results), 1)
            else:
                att_avg, part_avg, inatt_avg = 0.0, 0.0, 0.0

            label = f"Session #{s.id}"
            categories.append(label)
            attentive_vals.append(att_avg)
            partial_vals.append(part_avg)
            inattentive_vals.append(inatt_avg)

        return {
            "type": "sessions_comparison",
            "categories": categories,
            "series": [
                {"name": "Attentive %", "data": attentive_vals, "color": "#22c55e"},
                {"name": "Partial %", "data": partial_vals, "color": "#f59e0b"},
                {"name": "Inattentive %", "data": inattentive_vals, "color": "#ef4444"}
            ]
        }
    else:
        results = Result.query.filter_by(session_id=int(session_id)).all()
        categories = [r.student for r in results]
        attentive_vals = [float(r.attentive_percent) for r in results]
        partial_vals = [float(r.partial_percent) for r in results]
        inattentive_vals = [float(r.inattentive_percent) for r in results]

        return {
            "type": "students_breakdown",
            "session_id": int(session_id),
            "categories": categories,
            "series": [
                {"name": "Attentive %", "data": attentive_vals, "color": "#22c55e"},
                {"name": "Partial %", "data": partial_vals, "color": "#f59e0b"},
                {"name": "Inattentive %", "data": inattentive_vals, "color": "#ef4444"}
            ]
        }


def aggregate_session_summary(session_id: int | str, teacher_id: int = None) -> dict:
    """
    Combines pie chart, bar chart, and overall stats into one summary dict.
    """
    pie_data = aggregate_session_pie(session_id, teacher_id)
    bar_data = aggregate_session_bar(session_id, teacher_id)

    return {
        "session_id": session_id,
        "pie_chart": pie_data,
        "bar_chart": bar_data
    }
