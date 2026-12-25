import streamlit as st
from common import init_db, find_student

st.set_page_config(page_title="Student Search | Exam Seat Finder", page_icon="🎓", layout="centered")
init_db()

st.markdown("""
<style>
.stApp {background:#f3f7fc;}
.search-card {background:white; padding:1.5rem; border-radius:18px; border:1px solid #e1eaf5;}
.result {background:#eaf8f0; border:1px solid #b9e5ca; padding:1.2rem; border-radius:16px;}
.big-room {font-size:2rem; font-weight:800; color:#11623c;}
</style>
""", unsafe_allow_html=True)

st.title("🎓 Student Seat Search")
st.write("Enter your roll number to view your exam seating details.")

with st.container(border=True):
    roll = st.text_input("Roll Number / Student ID", placeholder="Example: 23A91A0001").strip()
    search = st.button("🔎 Find My Seat", type="primary", use_container_width=True)

if search:
    if not roll:
        st.warning("Please enter your roll number.")
    else:
        student = find_student(roll)
        if student is None:
            st.error("No seating record found for this roll number. Check the number and try again, or contact your exam administrator.")
        else:
            st.success("Seating allocation found.")
            st.markdown('<div class="result">', unsafe_allow_html=True)
            st.subheader(student["student_name"] or "Student")
            st.markdown(f'<div class="big-room">Room {student["room_number"] or "Not specified"}</div>', unsafe_allow_html=True)
            c1, c2 = st.columns(2)
            c1.metric("Block", student["block_name"] or "Not specified")
            c2.metric("Exam Time", student["exam_time"] or "Not specified")
            st.markdown("</div>", unsafe_allow_html=True)

            details = [
                ("Roll Number", student["roll_number"]),
                ("Exam", student["exam_name"]),
                ("Exam Date", student["exam_date"]),
                ("Exam Center", student["center_name"]),
            ]
            for label, value in details:
                if value:
                    st.write(f"**{label}:** {value}")

            st.info("Please verify your details with the official notice or invigilator. Reach the room before the reporting time.")

st.divider()
if st.button("⬅ Back to Home"):
    st.switch_page("app.py")
