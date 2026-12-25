import streamlit as st
from pathlib import Path

# ------------------------------------------------------------
# RAMYA AI AGENCY — Streamlit landing page
# Deploy on Streamlit Community Cloud or any Streamlit host.
# ------------------------------------------------------------
st.set_page_config(
    page_title="Ramya AI Agency | AI That Moves Business Forward",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="collapsed",
)

ROOT = Path(__file__).parent
IMG = ROOT / "images"

# Custom CSS
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Space+Grotesk:wght@400;500;600;700&display=swap');
:root { --bg:#080b16; --panel:#101629; --muted:#aab4ca; --white:#f7f8ff; --cyan:#6ee7f9; --violet:#a78bfa; }
html, body, [data-testid="stAppViewContainer"] { background:var(--bg); color:var(--white); font-family:'DM Sans',sans-serif; }
[data-testid="stHeader"] { background:rgba(8,11,22,0); }
.block-container { max-width:1180px; padding-top:1.2rem; padding-bottom:4rem; }
h1,h2,h3 { font-family:'Space Grotesk',sans-serif !important; letter-spacing:-.035em; color:var(--white); }
p, li { color:var(--muted); }
a { color:var(--cyan) !important; text-decoration:none; }
div[data-testid="stMarkdownContainer"] p { line-height:1.7; }
.nav { display:flex; align-items:center; justify-content:space-between; padding:12px 0 28px; border-bottom:1px solid rgba(255,255,255,.09); margin-bottom:38px; }
.brand { font-family:'Space Grotesk'; font-weight:700; font-size:1.2rem; color:#fff; }
.brand span { color:var(--cyan); }
.navtag { color:#cbd5e1; font-size:.9rem; }
.hero { padding:52px 0 38px; }
.eyebrow { display:inline-block; border:1px solid rgba(110,231,249,.35); background:rgba(110,231,249,.08); color:var(--cyan); border-radius:999px; padding:7px 13px; font-size:.78rem; font-weight:700; letter-spacing:.08em; text-transform:uppercase; }
.hero h1 { font-size:clamp(2.8rem,6vw,5.2rem); line-height:1.02; margin:22px 0 18px; }
.gradient { background:linear-gradient(90deg,#6ee7f9,#a78bfa 70%); -webkit-background-clip:text; -webkit-text-fill-color:transparent; }
.hero-copy { font-size:1.12rem; max-width:620px; }
.panel { background:linear-gradient(145deg,rgba(23,33,59,.96),rgba(13,18,35,.96)); border:1px solid rgba(167,139,250,.22); border-radius:24px; padding:25px; box-shadow:0 22px 70px rgba(0,0,0,.25); }
.metric { font-family:'Space Grotesk'; font-size:2rem; font-weight:700; color:#fff; }
.metric-label { color:#9eabc4; font-size:.82rem; }
.section-kicker { color:var(--cyan); font-size:.78rem; font-weight:700; text-transform:uppercase; letter-spacing:.13em; }
.section-title { font-size:2.45rem; margin:7px 0 10px; }
.service-card { min-height:225px; background:linear-gradient(160deg,#121b32,#0d1324); border:1px solid rgba(255,255,255,.09); border-radius:18px; padding:23px; }
.service-icon { font-size:1.8rem; margin-bottom:12px; }
.service-card h3 { font-size:1.15rem; margin:0 0 8px; }
.step { background:#111a30; border:1px solid rgba(255,255,255,.08); padding:20px; border-radius:16px; min-height:150px; }
.step-no { color:var(--cyan); font-family:'Space Grotesk'; font-weight:700; font-size:.85rem; }
.cta { background:linear-gradient(110deg,rgba(110,231,249,.13),rgba(167,139,250,.15)); border:1px solid rgba(110,231,249,.22); padding:34px; border-radius:24px; }
.footer { border-top:1px solid rgba(255,255,255,.09); margin-top:55px; padding-top:22px; color:#7f8ba5; font-size:.82rem; }
div.stButton > button, div.stFormSubmitButton > button { border:0; border-radius:999px; padding:.72rem 1.35rem; font-weight:700; color:#07111d; background:linear-gradient(90deg,#6ee7f9,#a78bfa); }
div.stButton > button:hover, div.stFormSubmitButton > button:hover { color:#07111d; border:0; filter:brightness(1.08); }
input, textarea { background:#111a30 !important; color:#fff !important; }
@media(max-width:700px){ .hero{padding-top:20px}.navtag{display:none}.section-title{font-size:2rem} }
</style>
""", unsafe_allow_html=True)

# Navigation
st.markdown("""
<div class="nav">
  <div class="brand">✦ RAMYA <span>AI AGENCY</span></div>
  <div class="navtag">AI Automation&nbsp;&nbsp; · &nbsp;&nbsp;Creative&nbsp;&nbsp; · &nbsp;&nbsp;Growth</div>
</div>
""", unsafe_allow_html=True)

# Hero
left, right = st.columns([1.15, .85], gap="large", vertical_alignment="center")
with left:
    st.markdown("""
    <div class="hero">
      <span class="eyebrow">✦ Your partner in the AI era</span>
      <h1>Make AI your<br><span class="gradient">unfair advantage.</span></h1>
      <p class="hero-copy">We help ambitious businesses work smarter with practical AI automation, intelligent agents and scroll-stopping digital experiences.</p>
    </div>
    """, unsafe_allow_html=True)
    c1, c2 = st.columns([1,1])
    with c1:
        if st.button("Let's build together ↗", use_container_width=True):
            st.session_state["show_contact"] = True
    with c2:
        if st.button("Explore our services ↓", use_container_width=True):
            st.session_state["show_services"] = True
with right:
    st.image(str(IMG / "hero.svg"), use_container_width=True)

st.markdown("<br>", unsafe_allow_html=True)
m1,m2,m3 = st.columns(3)
for col, number, label in [
    (m1,"24/7","AI-powered workflows"),
    (m2,"Less busywork","More time for growth"),
    (m3,"Built around you","Solutions that fit your goals")
]:
    with col:
        st.markdown(f'<div class="panel"><div class="metric">{number}</div><div class="metric-label">{label}</div></div>', unsafe_allow_html=True)

# Services
st.markdown("<br><br><div class='section-kicker'>What we do</div><div class='section-title'>Technology that works as hard as you do.</div><p>From your first automation to a connected AI-powered business, we turn possibilities into practical outcomes.</p>", unsafe_allow_html=True)
services = [
    ("🤖","AI Agents","Helpful AI assistants for customer support, lead qualification, research and everyday business tasks."),
    ("⚡","Workflow Automation","Connect your tools and remove repetitive work with smart, reliable workflows."),
    ("🎨","AI Content & Creatives","Create on-brand content, campaign ideas and visual assets that help your business stand out."),
    ("🌐","Websites & Landing Pages","Modern, conversion-focused digital experiences that clearly communicate your value."),
    ("📈","AI Strategy & Consulting","Find the right use cases, choose the right tools and build a roadmap that makes sense."),
    ("💬","Customer Experience","Make it easier for customers to discover, contact and engage with your business.")
]
cols = st.columns(3, gap="medium")
for i, (icon,title,desc) in enumerate(services):
    with cols[i%3]:
        st.markdown(f'<div class="service-card"><div class="service-icon">{icon}</div><h3>{title}</h3><p>{desc}</p></div>', unsafe_allow_html=True)
        st.write("")

# Process
st.markdown("<br><br><div class='section-kicker'>Simple by design</div><div class='section-title'>From idea to impact.</div>", unsafe_allow_html=True)
pcols = st.columns(3, gap="medium")
steps = [
    ("01","Discover","We understand your business, goals and the work slowing you down."),
    ("02","Design & build","We shape a practical solution and build around your existing workflow."),
    ("03","Launch & improve","We help you launch, learn and keep making the system better.")
]
for col,(num,title,desc) in zip(pcols,steps):
    with col:
        st.markdown(f'<div class="step"><div class="step-no">STEP {num}</div><h3>{title}</h3><p>{desc}</p></div>', unsafe_allow_html=True)

# CTA and contact form
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown("""
<div class="cta">
 <div class="section-kicker">Your next chapter starts here</div>
 <h2 style="font-size:2rem;margin:8px 0">Ready to make room for bigger ideas?</h2>
 <p>Tell us what you're building. Let's explore how AI can help you move forward.</p>
</div>
""", unsafe_allow_html=True)

with st.form("contact_form", clear_on_submit=False):
    st.markdown("### Start a conversation")
    a,b = st.columns(2)
    with a:
        name = st.text_input("Your name *", placeholder="Name")
        email = st.text_input("Email address *", placeholder="you@company.com")
    with b:
        company = st.text_input("Business / company", placeholder="Your business")
        service = st.selectbox("What are you interested in?", ["AI Agents","Workflow Automation","AI Content & Creatives","Website / Landing Page","AI Strategy","Not sure yet"])
    message = st.text_area("A little about your goals", placeholder="What would you like to improve or build?", height=110)
    submitted = st.form_submit_button("Send enquiry ↗")
    if submitted:
        if not name.strip() or not email.strip():
            st.error("Please enter your name and email address.")
        else:
            # No backend/email service is configured by default.
            st.success("Thanks! Your details are ready. Please connect an email/CRM service to receive enquiries automatically.")
            st.info(f"Enquiry from {name} ({email}) · {service}. Add your preferred email/WhatsApp integration before publishing.")

st.markdown("""
<div class="footer">
  <b style="color:#dce6ff">✦ RAMYA AI AGENCY</b><br>
  Building smarter ways to work, create and grow.<br><br>
  © 2026 Ramya AI Agency. All rights reserved.
</div>
""", unsafe_allow_html=True)
