import streamlit as st
from datetime import date, timedelta

# -------------------- CLASSES --------------------

class SyllabusPlanner:
    def __init__(self, syllabus, exam_date):
        self.topics = [t.strip() for t in syllabus.split(",") if t.strip()]
        self.exam_date = exam_date
        self.today = date.today()

    def generate_plan(self):
        days_left = (self.exam_date - self.today).days
        if days_left <= 0:
            return {}

        plan = {}
        topics_per_day = max(1, len(self.topics) // days_left + 1)

        index = 0
        for day in range(days_left):
            if index >= len(self.topics):
                break

            study_date = self.today + timedelta(days=day)
            plan[study_date] = self.topics[index:index + topics_per_day]
            index += topics_per_day

        return plan


class ProgressTracker:
    def __init__(self):
        if "completed" not in st.session_state:
            st.session_state.completed = []

    def mark_done(self, topic):
        if topic not in st.session_state.completed:
            st.session_state.completed.append(topic)

    def is_done(self, topic):
        return topic in st.session_state.completed

# -------------------- STREAMLIT UI --------------------

st.set_page_config(page_title="AI Study Planner", layout="centered")

st.title("📚 AI Study Planner")
st.write("Plan smart. Track progress. No excuses.")

syllabus = st.text_area(
    "Enter syllabus topics (comma separated)",
    placeholder="Arrays, Linked List, Stack, Queue, Trees, Graphs"
)

exam_date = st.date_input("Select exam date")

if st.button("Generate Study Plan"):
    if not syllabus.strip():
        st.error("Enter syllabus properly.")
    else:
        planner = SyllabusPlanner(syllabus, exam_date)
        plan = planner.generate_plan()
        tracker = ProgressTracker()

        if not plan:
            st.warning("Exam date must be in the future.")
        else:
            st.success("Study plan generated!")

            for study_date, topics in plan.items():
                st.subheader(f"📅 {study_date}")

                for topic in topics:
                    checked = tracker.is_done(topic)
                    if st.checkbox(topic, value=checked, key=f"{study_date}-{topic}"):
                        tracker.mark_done(topic)

# -------------------- PROGRESS SUMMARY --------------------

if "completed" in st.session_state:
    st.divider()
    st.subheader("📊 Progress Summary")
    st.write(f"Completed topics: {len(st.session_state.completed)}")
    st.write(st.session_state.completed)
