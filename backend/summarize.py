"""
Summarization module using Ollama running local LLM (qwen2.5:1.5b).
Provides backend logic and Flask blueprint for generating session engagement summaries.
"""
import requests
from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from data_aggregation import aggregate_session_summary

summarize_bp = Blueprint("summarize", __name__)
OLLAMA_URL = "http://127.0.0.1:11434/api/generate"
MODEL_NAME = "qwen2.5:1.5b"


def query_ollama(prompt: str) -> dict:
    """
    Sends a request to local Ollama server running qwen2.5:1.5b.
    """
    try:
        payload = {
            "model": MODEL_NAME,
            "prompt": prompt,
            "stream": False
        }
        res = requests.post(OLLAMA_URL, json=payload, timeout=30)
        if res.status_code == 200:
            data = res.json()
            return {
                "success": True,
                "summary": data.get("response", "").strip(),
                "model": MODEL_NAME
            }
        else:
            return {
                "success": False,
                "error": f"Ollama returned HTTP {res.status_code}: {res.text}"
            }
    except requests.exceptions.ConnectionError:
        return {
            "success": False,
            "error": f"Could not connect to Ollama at {OLLAMA_URL}. Ensure Ollama service is running locally."
        }
    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }


def generate_rule_based_fallback(summary_data: dict) -> str:
    """
    Generates a clear rule-based summary when Ollama is unavailable.
    """
    pie = summary_data.get("pie_chart", {})
    bar = summary_data.get("bar_chart", {})
    values = pie.get("values", [0.0, 0.0, 0.0])

    attentive = values[0] if len(values) > 0 else 0.0
    partial = values[1] if len(values) > 1 else 0.0
    inattentive = values[2] if len(values) > 2 else 0.0

    lines = []
    lines.append("### Automated Classroom Attention Summary")
    lines.append(f"- **Overall Attentive**: {attentive}%")
    lines.append(f"- **Partially Attentive**: {partial}%")
    lines.append(f"- **Inattentive**: {inattentive}%")

    if attentive >= 70:
        lines.append("\n**Classroom Focus Observation**: Your students maintained high focus and strong overall attention during this lecture session.")
    elif attentive >= 40:
        lines.append("\n**Classroom Focus Observation**: Moderate attention level observed across the classroom. A portion of students experienced intermittent distraction.")
    else:
        lines.append("\n**Classroom Focus Observation**: Lower attention levels detected during this session. Consider adjusting lecture pace or inserting interactive activities.")

    series = bar.get("series", [])
    categories = bar.get("categories", [])
    if series and categories and bar.get("type") == "students_breakdown":
        att_data = series[0].get("data", [])

        low_students = []
        for student, att_pct in zip(categories, att_data):
            if att_pct < 50:
                low_students.append(f"{student} ({att_pct}%)")

        if low_students:
            lines.append(f"\n**Students Who May Need Focus Support**: {', '.join(low_students)}")
        else:
            lines.append("\n**Student Focus Summary**: All students demonstrated sustained attention throughout the session.")

    lines.append("\n**Teaching Strategy Recommendations**:")
    lines.append("1. Try incorporating quick interactive polls or check-in questions mid-lecture to boost focus.")
    lines.append("2. Pay extra attention to students who show signs of posture or gaze fatigue during longer instructional blocks.")

    return "\n".join(lines)


def generate_llm_summary(session_id: str | int, teacher_id: int = None) -> dict:
    """
    Fetches session data, builds prompt, and queries Ollama (qwen2.5:1.5b).
    """
    summary_data = aggregate_session_summary(session_id, teacher_id=teacher_id)
    if "error" in summary_data:
        return summary_data

    pie = summary_data.get("pie_chart", {})
    bar = summary_data.get("bar_chart", {})

    attentive = pie.get("values", [0.0, 0.0, 0.0])[0] if pie.get("values") else 0.0
    partial = pie.get("values", [0.0, 0.0, 0.0])[1] if pie.get("values") else 0.0
    inattentive = pie.get("values", [0.0, 0.0, 0.0])[2] if pie.get("values") else 0.0

    prompt = (
        f"You are a helpful educational consultant writing a summary report for a classroom teacher.\n"
        f"Analyze the following student attention metrics for Session #{session_id}:\n"
        f"- Attentive Student Ratio: {attentive}%\n"
        f"- Partially Attentive Ratio: {partial}%\n"
        f"- Inattentive Student Ratio: {inattentive}%\n"
        f"Breakdown Category: {bar.get('type')}\n"
        f"Students/Sessions Analyzed: {bar.get('categories', [])}\n\n"
        f"Please write a professional, warm, and highly practical report directly addressing the teacher. Include 3 sections:\n"
        f"1. Executive Overview: A clear summary of how well the class maintained attention.\n"
        f"2. Key Student Attention Insights: Specific observations on student focus levels and any students who may benefit from extra support.\n"
        f"3. Practical Teaching Recommendations: 2-3 concrete classroom strategies for the teacher to enhance attention in future lectures.\n"
        f"Do NOT mention AI model names, Ollama, prompt instructions, or technical jargon."
    )

    ollama_res = query_ollama(prompt)

    if ollama_res.get("success"):
        return {
            "session_id": session_id,
            "summary": ollama_res["summary"],
            "model": MODEL_NAME,
            "status": "success",
            "is_llm": True
        }
    else:
        fallback_text = generate_rule_based_fallback(summary_data)
        return {
            "session_id": session_id,
            "summary": fallback_text,
            "model": MODEL_NAME,
            "status": "fallback",
            "is_llm": False,
            "warning": ollama_res.get("error")
        }


@summarize_bp.route("/summarize/<session_id>", methods=["GET"])
@jwt_required()
def summarize_session(session_id):
    teacher_id = get_jwt_identity()
    result = generate_llm_summary(session_id, teacher_id=teacher_id)
    if "error" in result:
        return jsonify(result), 400
    return jsonify(result), 200
