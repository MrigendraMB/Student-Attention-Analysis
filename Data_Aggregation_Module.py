"""Data aggregation module for attention analytics.

Author: Mrigendra Man Baidhya
"""

from __future__ import annotations

import json
import os
from dataclasses import dataclass
from typing import Dict, List, Optional

import pandas as pd


AUTHOR = "Mrigendra Man Baidhya"


@dataclass
class AggregationResult:
    student_summary: pd.DataFrame
    class_analytics: pd.DataFrame
    time_breakdown: pd.DataFrame
    insights: pd.DataFrame


class DataAggregationModule:
    """Aggregates frame-level attention CSV into analytics artifacts."""

    def __init__(self, target_fps: int = 4):
        self.target_fps = target_fps

    @staticmethod
    def _required_columns() -> List[str]:
        return ["Frame", "Student", "Yaw", "Pitch", "Attention"]

    def load_frame_data(self, frame_csv_path: str) -> pd.DataFrame:
        if not os.path.exists(frame_csv_path):
            raise FileNotFoundError(f"Frame CSV not found: {frame_csv_path}")

        df = pd.read_csv(frame_csv_path)
        missing = [c for c in self._required_columns() if c not in df.columns]
        if missing:
            raise ValueError(f"Frame CSV missing required columns: {missing}")

        df["Frame"] = pd.to_numeric(df["Frame"], errors="coerce")
        df["Yaw"] = pd.to_numeric(df["Yaw"], errors="coerce")
        df["Pitch"] = pd.to_numeric(df["Pitch"], errors="coerce")
        df = df.dropna(subset=["Frame", "Student", "Attention"]).copy()
        df["Frame"] = df["Frame"].astype(int)
        return df

    def load_summary_data(self, summary_csv_path: str) -> Optional[pd.DataFrame]:
        if not summary_csv_path:
            return None
        if not os.path.exists(summary_csv_path):
            return None
        return pd.read_csv(summary_csv_path)

    def student_wise_attention_summary(self, frame_df: pd.DataFrame) -> pd.DataFrame:
        counts = (
            frame_df.groupby(["Student", "Attention"]).size().reset_index(name="count")
        )

        pivot = counts.pivot(index="Student", columns="Attention", values="count").fillna(0)
        for col in ["Attentive", "Partial", "Inattentive"]:
            if col not in pivot.columns:
                pivot[col] = 0

        pivot = pivot[["Attentive", "Partial", "Inattentive"]]
        pivot["Total"] = pivot.sum(axis=1)

        for col in ["Attentive", "Partial", "Inattentive"]:
            pivot[f"{col} %"] = ((pivot[col] / pivot["Total"]) * 100).round(2)

        result = pivot.reset_index().sort_values("Student")
        return result

    def class_level_analytics(self, frame_df: pd.DataFrame) -> pd.DataFrame:
        total_rows = len(frame_df)
        attention_counts = frame_df["Attention"].value_counts()

        attentive = int(attention_counts.get("Attentive", 0))
        partial = int(attention_counts.get("Partial", 0))
        inattentive = int(attention_counts.get("Inattentive", 0))

        overall_focus_score = round(((attentive + 0.5 * partial) / total_rows) * 100, 2) if total_rows else 0.0

        metrics = [
            {"metric": "total_records", "value": total_rows},
            {"metric": "avg_yaw", "value": round(float(frame_df["Yaw"].mean()), 3) if total_rows else 0.0},
            {"metric": "avg_pitch", "value": round(float(frame_df["Pitch"].mean()), 3) if total_rows else 0.0},
            {"metric": "attentive_pct", "value": round((attentive / total_rows) * 100, 2) if total_rows else 0.0},
            {"metric": "partial_pct", "value": round((partial / total_rows) * 100, 2) if total_rows else 0.0},
            {"metric": "inattentive_pct", "value": round((inattentive / total_rows) * 100, 2) if total_rows else 0.0},
            {"metric": "overall_focus_score", "value": overall_focus_score},
            {"metric": "student_count", "value": int(frame_df["Student"].nunique()) if total_rows else 0},
        ]

        return pd.DataFrame(metrics)

    def time_based_attention_breakdown(
        self,
        frame_df: pd.DataFrame,
        source_fps: Optional[float] = None,
        window_seconds: int = 30,
    ) -> pd.DataFrame:
        fps = source_fps if source_fps and source_fps > 0 else float(self.target_fps)
        data = frame_df.copy()
        data["TimeSec"] = (data["Frame"] / fps).round(2)
        data["TimeWindowSec"] = ((data["TimeSec"] // window_seconds) * window_seconds).astype(int)

        grouped = (
            data.groupby(["TimeWindowSec", "Attention"])\
                .size()\
                .reset_index(name="count")
        )

        result = grouped.pivot(
            index="TimeWindowSec", columns="Attention", values="count"
        ).fillna(0)

        for col in ["Attentive", "Partial", "Inattentive"]:
            if col not in result.columns:
                result[col] = 0

        result = result[["Attentive", "Partial", "Inattentive"]]
        result["Total"] = result.sum(axis=1)
        result["FocusScore"] = (
            ((result["Attentive"] + 0.5 * result["Partial"]) / result["Total"]) * 100
        ).round(2)

        return result.reset_index().sort_values("TimeWindowSec")

    def detect_attention_patterns(self, frame_df: pd.DataFrame) -> pd.DataFrame:
        insights: List[Dict[str, str | float | int]] = []

        for student, data in frame_df.sort_values("Frame").groupby("Student"):
            attention_series = data["Attention"].tolist()
            inattentive_ratio = float((data["Attention"] == "Inattentive").mean()) if len(data) else 0.0

            longest_inattentive_streak = 0
            current_streak = 0
            for state in attention_series:
                if state == "Inattentive":
                    current_streak += 1
                    longest_inattentive_streak = max(longest_inattentive_streak, current_streak)
                else:
                    current_streak = 0

            if inattentive_ratio >= 0.40:
                insights.append(
                    {
                        "student": student,
                        "pattern": "high_inattentive_ratio",
                        "value": round(inattentive_ratio * 100, 2),
                        "detail": "Inattentive ratio is above 40%.",
                    }
                )

            if longest_inattentive_streak >= 5:
                insights.append(
                    {
                        "student": student,
                        "pattern": "long_inattentive_streak",
                        "value": longest_inattentive_streak,
                        "detail": "Sustained inattentive streak detected.",
                    }
                )

        if not insights:
            insights.append(
                {
                    "student": "Class",
                    "pattern": "no_critical_pattern",
                    "value": 0,
                    "detail": "No major negative attention pattern detected.",
                }
            )

        return pd.DataFrame(insights)

    def aggregate(
        self,
        frame_csv_path: str,
        summary_csv_path: Optional[str] = None,
        source_fps: Optional[float] = None,
    ) -> AggregationResult:
        frame_df = self.load_frame_data(frame_csv_path)
        _ = self.load_summary_data(summary_csv_path)

        student_summary = self.student_wise_attention_summary(frame_df)
        class_analytics = self.class_level_analytics(frame_df)
        time_breakdown = self.time_based_attention_breakdown(frame_df, source_fps=source_fps)
        insights = self.detect_attention_patterns(frame_df)

        return AggregationResult(
            student_summary=student_summary,
            class_analytics=class_analytics,
            time_breakdown=time_breakdown,
            insights=insights,
        )

    def save_reports(self, result: AggregationResult, output_dir: str) -> Dict[str, str]:
        os.makedirs(output_dir, exist_ok=True)

        student_path = os.path.join(output_dir, "student_attention_summary.csv")
        class_path = os.path.join(output_dir, "class_analytics.csv")
        time_path = os.path.join(output_dir, "time_attention_breakdown.csv")
        insights_path = os.path.join(output_dir, "attention_insights.csv")
        json_path = os.path.join(output_dir, "aggregated_report.json")

        result.student_summary.to_csv(student_path, index=False)
        result.class_analytics.to_csv(class_path, index=False)
        result.time_breakdown.to_csv(time_path, index=False)
        result.insights.to_csv(insights_path, index=False)

        json_payload = {
            "student_summary": result.student_summary.to_dict(orient="records"),
            "class_analytics": result.class_analytics.to_dict(orient="records"),
            "time_breakdown": result.time_breakdown.to_dict(orient="records"),
            "insights": result.insights.to_dict(orient="records"),
            "author": AUTHOR,
        }
        with open(json_path, "w", encoding="utf-8") as fp:
            json.dump(json_payload, fp, indent=2)

        return {
            "student_summary_csv": student_path,
            "class_analytics_csv": class_path,
            "time_breakdown_csv": time_path,
            "insights_csv": insights_path,
            "aggregated_report_json": json_path,
        }


if __name__ == "__main__":
    print("=" * 72)
    print(f"Data Aggregation Module | Author: {AUTHOR}")
    print("Import this module in backend/dashboard to generate analytics reports.")
    print("=" * 72)
