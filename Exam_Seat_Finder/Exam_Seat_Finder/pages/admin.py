import streamlit as st
import pandas as pd
from common import (
    init_db, get_admin_password, upsert_allocations,
    count_records, clear_records
)

st.set_page_config(page_title="Admin Upload | Exam Seat Finder", page_icon="🔐", layout="wide")
init_db()

st.title("🔐 Admin Portal")
st.write("Upload the approved Excel seating-allocation sheet and publish the records.")

if "admin_authenticated" not in st.session_state:
    st.session_state.admin_authenticated = False

if not st.session_state.admin_authenticated:
    with st.container(border=True):
        st.subheader("Administrator Login")
        password = st.text_input("Admin Password", type="password")
        if st.button("Login", type="primary"):
            if password == get_admin_password():
                st.session_state.admin_authenticated = True
                st.rerun()
            else:
                st.error("Incorrect password.")
    st.caption("Local demo default password: change-me-now. Change it before using real student information.")
    st.stop()

top1, top2 = st.columns([3, 1])
with top1:
    st.success(f"Logged in • {count_records()} student records currently published")
with top2:
    if st.button("Logout"):
        st.session_state.admin_authenticated = False
        st.rerun()

st.markdown("### 1. Upload Excel file")
st.write("Supported formats: .xlsx and .xls. The first worksheet is read.")
uploaded = st.file_uploader("Choose seating allocation Excel file", type=["xlsx", "xls"])

if uploaded:
    try:
        df = pd.read_excel(uploaded, dtype=str).fillna("")
        df.columns = [str(c).strip() for c in df.columns]
        if df.empty:
            st.warning("The uploaded worksheet has no data rows.")
            st.stop()

        st.markdown("### 2. Preview and map columns")
        st.dataframe(df.head(10), use_container_width=True)

        columns = ["— Not available —"] + list(df.columns)

        def choose(label, suggested):
            default = next((i + 1 for i, c in enumerate(df.columns)
                            if any(word in c.lower() for word in suggested)), 0)
            return st.selectbox(label, columns, index=default, key=f"map_{label}")

        st.caption("Choose which Excel column contains each field. Only Roll Number, Room Number and Block are required.")
        c1, c2, c3 = st.columns(3)
        with c1:
            roll_col = choose("Roll Number column", ["roll", "hall ticket", "student id", "id"])
            name_col = choose("Student Name column", ["name", "student"])
        with c2:
            room_col = choose("Room Number column", ["room", "hall"])
            block_col = choose("Block Name column", ["block", "building"])
        with c3:
            date_col = choose("Exam Date column", ["date"])
            time_col = choose("Exam Time column", ["time", "session"])
        c4, c5 = st.columns(2)
        with c4:
            exam_col = choose("Exam Name column", ["exam", "subject", "test"])
        with c5:
            center_col = choose("Exam Center column", ["center", "centre", "college"])

        if st.button("📤 Publish Seating Data", type="primary", use_container_width=True):
            if "— Not available —" in [roll_col, room_col, block_col]:
                st.error("Please map Roll Number, Room Number and Block columns.")
            else:
                def get_value(row, col):
                    return str(row[col]).strip() if col != "— Not available —" else ""

                records = []
                skipped = 0
                for _, row in df.iterrows():
                    roll_value = get_value(row, roll_col)
                    if not roll_value:
                        skipped += 1
                        continue
                    records.append((
                        roll_value,
                        get_value(row, name_col),
                        get_value(row, room_col),
                        get_value(row, block_col),
                        get_value(row, date_col),
                        get_value(row, time_col),
                        get_value(row, exam_col),
                        get_value(row, center_col),
                    ))

                if not records:
                    st.error("No valid roll numbers found. Please check your Excel file.")
                else:
                    upsert_allocations(records)
                    st.success(f"Published {len(records)} student records successfully. Skipped {skipped} blank roll-number rows.")
                    st.info("Students can now search using their roll number on the Student Portal.")

    except Exception as e:
        st.error(f"Could not read this Excel file: {e}")
        st.info("Please check that the file is a valid Excel workbook and is not password-protected.")

st.divider()
st.markdown("### 3. Data management")
st.warning("Clearing records removes all currently published seating allocations from this app's local database.")
confirm = st.checkbox("I understand that this permanently deletes all published records.")
if st.button("🗑️ Clear All Published Records", disabled=not confirm):
    clear_records()
    st.success("All published records have been cleared.")

if st.button("⬅ Back to Home"):
    st.switch_page("app.py")
