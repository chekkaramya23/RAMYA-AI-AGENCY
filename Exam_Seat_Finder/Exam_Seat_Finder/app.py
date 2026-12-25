import streamlit as st
from common import init_db

st.set_page_config(page_title="Exam Seat Finder", page_icon="🎓", layout="centered")
init_db()

st.markdown("""
<style>
.stApp {background: linear-gradient(135deg,#eef5ff 0%,#f8fbff 55%,#edfdf7 100%);}
.hero {padding: 2rem; border-radius: 22px; background: linear-gradient(120deg,#102a56,#1769aa); color:white; text-align:center;}
.hero h1 {color:white; font-size:2.3rem;}
.hero p {color:#e5f1ff; font-size:1.05rem;}
.note {background:#ffffff; padding:1rem 1.2rem; border-radius:14px; border:1px solid #dce8f5;}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
  <h1>🎓 EXAM SEAT FINDER</h1>
  <p>Find your exam room, block and schedule using your roll number.</p>
</div>
""", unsafe_allow_html=True)

st.write("")
st.markdown("### Choose a portal")
left, right = st.columns(2)
with left:
    st.markdown("#### 👩‍🎓 Student Portal")
    st.write("Enter your roll number to find your allotted exam details.")
    if st.button("Open Student Search", use_container_width=True):
        st.switch_page("pages/student.py")
with right:
    st.markdown("#### 🔐 Admin Portal")
    st.write("Upload an Excel seating list and publish the allocations.")
    if st.button("Open Admin Upload", use_container_width=True):
        st.switch_page("pages/admin.py")

st.write("")
st.markdown("""
<div class="note">
<b>For students:</b> Keep your roll number ready. Use the exact roll number
provided by your college or examination authority.
<br><br>
<b>For administrators:</b> Upload the latest approved seating-allocation
Excel file and verify the column mapping before publishing.
</div>
""", unsafe_allow_html=True)

st.caption("Exam Seat Finder • Demo application. Follow your institution's official instructions.")
