import streamlit as st
from pathlib import Path
import urllib.parse

st.set_page_config(
    page_title="Ramya AI Agency | AI Automation Studio",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# EDIT THESE TWO VALUES WITH YOUR REAL CONTACT DETAILS
PHONE_NUMBER = "+91 8186950150"
EMAIL_ADDRESS = "chekkaramya23@gmail.com"
WHATSAPP_NUMBER = "918186950150"  # digits only, e.g. 919876543210

ROOT = Path(__file__).parent
IMAGES = ROOT / "images"

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@400;500;600;700;800&display=swap');
:root { --bg:#080b18; --panel:#11172a; --muted:#aab2c8; --white:#f7f8ff; --purple:#9b7bff; --cyan:#5ee7f7; }
html, body, [class*="css"] { font-family:'DM Sans',sans-serif; }
.stApp { background: radial-gradient(ellipse at 78% 4%, #252052 0%, transparent 34%), radial-gradient(ellipse at 0% 48%, #102d43 0%, transparent 32%), var(--bg); color:var(--white); }
.block-container { max-width:1180px; padding-top:1.2rem; padding-bottom:4rem; }
header, footer {visibility:hidden;}
#MainMenu {visibility:hidden;}
div[data-testid="stVerticalBlock"] { gap: .65rem; }
.nav { display:flex; justify-content:space-between; align-items:center; padding:12px 0 24px; border-bottom:1px solid #ffffff18; margin-bottom:34px; }
.brand {font-family:Manrope,sans-serif;font-size:20px;font-weight:800;letter-spacing:-.7px;color:#fff;}
.brand span {color:var(--cyan);}
.navtag {color:#b9c1d6;font-size:13px;letter-spacing:1.3px;text-transform:uppercase;}
.eyebrow {color:var(--cyan);font-size:12px;font-weight:800;letter-spacing:2.6px;text-transform:uppercase;margin-bottom:14px;}
.hero-title {font-family:Manrope,sans-serif;font-size:clamp(42px,6vw,72px);line-height:1.06;font-weight:800;letter-spacing:-3px;margin:0 0 22px;color:#fff;}
.gradient {background:linear-gradient(90deg,#a98bff,#5ee7f7);-webkit-background-clip:text;background-clip:text;color:transparent;}
.lead {font-size:17px;line-height:1.8;color:#b8c1d7;max-width:620px;}
.pill {display:inline-block;border:1px solid #8e7cff66;background:#8e7cff18;color:#d7ceff;padding:8px 13px;border-radius:99px;font-size:12px;margin-bottom:18px;}
.cta {display:inline-block;background:linear-gradient(100deg,#9274ff,#42cfe8);color:#080b18!important;font-weight:800;padding:14px 22px;border-radius:12px;text-decoration:none;margin:14px 10px 8px 0;}
.ghost {display:inline-block;border:1px solid #ffffff35;color:#f3f4ff!important;padding:13px 20px;border-radius:12px;text-decoration:none;margin:14px 0 8px;}
.hero-card {background:linear-gradient(145deg,#1c2544,#101629 70%);border:1px solid #ffffff20;border-radius:26px;padding:28px;box-shadow:0 25px 80px #0008;}
.metric {background:#ffffff0b;border:1px solid #ffffff14;border-radius:16px;padding:17px;margin-top:12px;}
.metric b {font-size:25px;color:#fff;display:block;}
.metric span {font-size:12px;color:#aab4ce;}
.section {padding-top:72px;}
.kicker {color:var(--cyan);font-size:12px;letter-spacing:2.5px;font-weight:800;text-transform:uppercase;}
.heading {font-family:Manrope,sans-serif;font-size:clamp(30px,4vw,44px);font-weight:800;letter-spacing:-1.5px;color:#fff;margin:9px 0 12px;}
.sub {color:#aeb8ce;line-height:1.75;font-size:15px;max-width:720px;}
.card {height:100%;background:linear-gradient(145deg,#151d34,#0e1425);border:1px solid #ffffff17;border-radius:19px;padding:23px;min-height:190px;}
.icon {font-size:25px;margin-bottom:14px;}
.card h3 {font-family:Manrope,sans-serif;color:#fff;font-size:18px;margin:0 0 9px;}
.card p {color:#aeb8ce;font-size:14px;line-height:1.7;margin:0;}
.tag {display:inline-block;border:1px solid #6ddff244;color:#8ceafa;border-radius:99px;padding:5px 10px;font-size:11px;margin:5px 5px 0 0;}
.step {border-left:2px solid #8e7cff;padding:2px 0 4px 17px;margin:12px 0;}
.step b {color:#fff;display:block;margin-bottom:5px;}
.step span {color:#aeb8ce;font-size:14px;line-height:1.6;}
.contact {background:linear-gradient(120deg,#211b48,#102b3b);border:1px solid #ffffff22;border-radius:25px;padding:32px;}
.small {color:#8792ad;font-size:12px;line-height:1.6;}
a {text-decoration:none;}
hr {border-color:#ffffff18;margin:30px 0;}
div.stButton > button {background:linear-gradient(100deg,#9274ff,#42cfe8);color:#080b18;border:0;border-radius:11px;font-weight:800;padding:.7rem 1.2rem;}
div.stButton > button:hover {border:0;filter:brightness(1.08);color:#080b18;}
label {color:#dce2f5!important;}
input, textarea {background:#11172a!important;color:#fff!important;}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="nav">
  <div class="brand">RAMYA<span>✦</span> AI AGENCY</div>
  <div class="navtag">AI Automation Studio&nbsp;&nbsp; • &nbsp;&nbsp;Built for business</div>
</div>
""", unsafe_allow_html=True)

left, right = st.columns([1.25, .75], gap="large")
with left:
    st.markdown("""
    <div style="padding-top:25px">
      <div class="pill">✦ &nbsp; SMARTER WORK STARTS HERE</div>
      <div class="hero-title">Make your business<br>work <span class="gradient">smarter.</span></div>
      <div class="lead">I design AI-powered assistants and automation workflows that help businesses save time, respond faster, and create better customer experiences.</div>
      <a class="cta" href="#contact">Let’s work together&nbsp; ↗</a>
      <a class="ghost" href="#services">Explore services&nbsp; ↓</a>
      <div style="color:#8792ad;font-size:12px;margin-top:22px;letter-spacing:1px">AI AGENTS &nbsp; • &nbsp; WORKFLOW AUTOMATION &nbsp; • &nbsp; BUSINESS SYSTEMS</div>
    </div>
    """, unsafe_allow_html=True)
with right:
    st.markdown("""
    <div class="hero-card">
      <div style="font-size:12px;letter-spacing:2px;color:#8ceafa;font-weight:800">YOUR AI ADVANTAGE</div>
      <div style="font-family:Manrope;font-size:27px;font-weight:800;line-height:1.2;margin:14px 0">Less repetitive work.<br><span style="color:#9f8aff">More room to grow.</span></div>
      <p style="color:#aeb8ce;font-size:14px;line-height:1.7">Practical AI solutions designed around the way your business works.</p>
      <div class="metric"><b>24/7</b><span>Always-on customer assistance</span></div>
      <div class="metric"><b>Smart</b><span>Automated everyday workflows</span></div>
      <div class="metric"><b>More time</b><span>Focus on customers and growth</span></div>
      <div style="margin-top:20px;color:#8ceafa;font-size:12px">✦ &nbsp; HUMAN-CENTRED AI AUTOMATION</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown('<div class="section" id="about"><div class="kicker">A little about me</div><div class="heading">Technology should make business easier.</div><div class="sub">I’m Ramya, building practical AI automation solutions for businesses that want to work smarter. My focus is on understanding repetitive tasks, designing useful AI assistants, and creating workflows that make everyday operations simpler.</div></div>', unsafe_allow_html=True)

st.markdown('<div class="section" id="services"><div class="kicker">What I can build</div><div class="heading">AI solutions for everyday business.</div><div class="sub">From first customer enquiry to follow-up, thoughtful automation can help your team spend less time on repetitive tasks.</div></div>', unsafe_allow_html=True)
services = [
    ("💬","AI Customer Support","An AI assistant that answers common questions and helps customers get information quickly."),
    ("🎯","Lead Capture & Qualification","Capture enquiries, collect key details, and organise potential customers for follow-up."),
    ("📅","Appointment Booking","Help customers request appointments and reduce back-and-forth scheduling."),
    ("🔁","Follow-up Automation","Create timely follow-up workflows for enquiries, reminders, and customer updates."),
    ("🧠","Custom AI Agents","Purpose-built assistants for repetitive tasks in your business."),
    ("⚙️","Workflow Automation","Connect everyday tools and streamline tasks that take up valuable time.")
]
cols = st.columns(3, gap="medium")
for i, (ico, title, desc) in enumerate(services):
    with cols[i % 3]:
        st.markdown(f'<div class="card"><div class="icon">{ico}</div><h3>{title}</h3><p>{desc}</p></div>', unsafe_allow_html=True)

st.markdown('<div class="section" id="industries"><div class="kicker">Who I work with</div><div class="heading">Built around your kind of business.</div><div class="sub">AI automation can be adapted to different industries and business workflows.</div></div>', unsafe_allow_html=True)
industries = [
    ("🦷","Dental & Healthcare","Appointment requests, FAQs and patient enquiry routing."),
    ("🏡","Real Estate","Property enquiries, lead qualification and viewing requests."),
    ("👗","Boutiques & Retail","Product questions, customer support and order enquiries."),
    ("🏋️","Gyms & Fitness","Membership enquiries, class information and trial follow-ups.")
]
cols = st.columns(4, gap="medium")
for i, (ico, title, desc) in enumerate(industries):
    with cols[i]:
        st.markdown(f'<div class="card"><div class="icon">{ico}</div><h3>{title}</h3><p>{desc}</p></div>', unsafe_allow_html=True)

st.markdown('<div class="section" id="portfolio"><div class="kicker">Selected concepts</div><div class="heading">What an AI-powered workflow could look like.</div><div class="sub">These are concept demonstrations that show the type of solutions I can develop. They are not presented as completed client projects.</div></div>', unsafe_allow_html=True)
projects = [
    ("01 / CLINIC","Dental Clinic AI Assistant","Answers common clinic questions, collects appointment preferences and routes requests to the team.","FAQ assistant • Appointment enquiry"),
    ("02 / REAL ESTATE","Property Lead Assistant","Collects buyer preferences, budget range and location to organise property enquiries.","Lead capture • Qualification"),
    ("03 / FITNESS","Gym Enquiry Assistant","Shares membership information, answers class FAQs and captures trial-session requests.","Customer support • Follow-up")
]
cols = st.columns(3, gap="medium")
for i, (num, title, desc, tags) in enumerate(projects):
    with cols[i]:
        st.markdown(f'<div class="card" style="min-height:235px"><div class="kicker">{num}</div><h3 style="margin-top:15px">{title}</h3><p>{desc}</p><div style="margin-top:15px"><span class="tag">{tags.split(" • ")[0]}</span><span class="tag">{tags.split(" • ")[1]}</span></div></div>', unsafe_allow_html=True)

st.markdown('<div class="section"><div class="kicker">Simple, collaborative process</div><div class="heading">From business challenge to smart solution.</div></div>', unsafe_allow_html=True)
a, b = st.columns(2, gap="large")
with a:
    for n, title, desc in [
        ("01","Understand","We discuss your business, goals and repetitive tasks."),
        ("02","Plan","I map out a practical AI solution around your workflow.")
    ]:
        st.markdown(f'<div class="step"><b>{n} &nbsp; {title}</b><span>{desc}</span></div>', unsafe_allow_html=True)
with b:
    for n, title, desc in [
        ("03","Build & test","The solution is created and checked against the agreed use case."),
        ("04","Launch & improve","We review how it works and identify useful improvements.")
    ]:
        st.markdown(f'<div class="step"><b>{n} &nbsp; {title}</b><span>{desc}</span></div>', unsafe_allow_html=True)

st.markdown('<div class="section" id="contact"><div class="contact"><div class="kicker">Let’s build something useful</div><div class="heading">Have a task you’d love to automate?</div><div class="sub">Tell me a little about your business and what you’d like to improve. Let’s explore what AI can do for you.</div></div></div>', unsafe_allow_html=True)

c1, c2, c3 = st.columns([1,1,1], gap="medium")
with c1:
    st.markdown(f'<div class="card"><div class="icon">📞</div><h3>Call me</h3><p>{PHONE_NUMBER}</p></div>', unsafe_allow_html=True)
with c2:
    st.markdown(f'<div class="card"><div class="icon">✉️</div><h3>Email me</h3><p>{EMAIL_ADDRESS}</p></div>', unsafe_allow_html=True)
with c3:
    st.markdown('<div class="card"><div class="icon">💬</div><h3>WhatsApp</h3><p>Start a conversation about your project.</p></div>', unsafe_allow_html=True)

wa_url = f"https://wa.me/{WHATSAPP_NUMBER}?text={urllib.parse.quote('Hi Ramya, I am interested in AI automation for my business.')}"
mailto = f"mailto:{EMAIL_ADDRESS}?subject={urllib.parse.quote('AI Automation Enquiry')}"
st.markdown(f'<a class="cta" href="{wa_url}" target="_blank">Message on WhatsApp ↗</a><a class="ghost" href="{mailto}">Send an Email ↗</a>', unsafe_allow_html=True)

st.markdown("""
<hr>
<div style="display:flex;justify-content:space-between;gap:15px;flex-wrap:wrap">
  <div class="brand">RAMYA<span>✦</span> AI AGENCY</div>
  <div class="small">AI Automation Studio · Built with purpose.<br>© 2026 Ramya AI Agency. All rights reserved.</div>
</div>
""", unsafe_allow_html=True)

with st.expander("Website owner: update your contact details"):
    st.write("Open app.py and edit PHONE_NUMBER, EMAIL_ADDRESS and WHATSAPP_NUMBER at the top of the file before deployment.")
