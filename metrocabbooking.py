
import streamlit as st

st.set_page_config(
    page_title="Ramya AI Agency | Smart Business Automation",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&family=Noto+Sans+Telugu:wght@300;400;500;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Poppins', 'Noto Sans Telugu', sans-serif;
}

.stApp {
    background: #f8f9ff;
}

header, footer {
    visibility: hidden;
}

.block-container {
    padding: 1rem 6% 3rem 6%;
    max-width: 1400px;
}

.hero {
    background: linear-gradient(120deg, #17134d, #5236b9, #a044d1);
    padding: 65px 35px;
    border-radius: 25px;
    color: white;
    text-align: center;
    margin-top: 20px;
    box-shadow: 0 15px 40px rgba(70,40,150,.2);
}

.hero h1 {
    font-size: 44px;
    font-weight: 800;
    line-height: 1.35;
}

.hero p {
    font-size: 18px;
    color: #eeeaff;
    line-height: 1.9;
}

.tag {
    display: inline-block;
    padding: 9px 20px;
    background: rgba(255,255,255,.17);
    border: 1px solid rgba(255,255,255,.3);
    border-radius: 30px;
    font-size: 14px;
}

.main-btn {
    display: inline-block;
    background: linear-gradient(90deg,#ffb347,#ff6b81);
    padding: 14px 30px;
    border-radius: 30px;
    color: white !important;
    text-decoration: none !important;
    font-weight: 700;
    margin-top: 15px;
}

.section-title {
    text-align: center;
    font-size: 32px;
    font-weight: 800;
    color: #27205f;
    margin-top: 55px;
}

.section-sub {
    text-align: center;
    color: #686982;
    font-size: 16px;
    margin-bottom: 30px;
}

.service-card {
    background: white;
    padding: 25px;
    border-radius: 18px;
    border: 1px solid #e9e5ff;
    box-shadow: 0 7px 22px rgba(35,25,90,.06);
    min-height: 210px;
    margin-bottom: 15px;
}

.service-card h3 {
    color: #5236b9;
    font-size: 20px;
}

.service-card p {
    color: #66677b;
    line-height: 1.8;
}

.business-card {
    background: white;
    border-radius: 18px;
    padding: 12px;
    border: 1px solid #e9e5ff;
    box-shadow: 0 5px 20px rgba(30,20,80,.07);
    height: 100%;
}

.business-card img {
    width: 100%;
    height: 155px;
    object-fit: cover;
    border-radius: 13px;
}

.business-card h4 {
    color: #3e2a94;
    margin-bottom: 5px;
}

.business-card p {
    font-size: 13px;
    color: #696980;
    line-height: 1.7;
}

.benefit {
    background: linear-gradient(120deg,#eeeaff,#fff0f7);
    padding: 25px;
    border-radius: 17px;
    text-align: center;
    min-height: 145px;
}

.benefit h3 {
    color: #5335ad;
}

.contact-box {
    background: linear-gradient(120deg,#21164f,#6841bd);
    padding: 40px 25px;
    border-radius: 23px;
    color: white;
    text-align: center;
}

.contact-box h2 {
    color: white;
}

.contact-box p {
    color: #eee8ff;
}

.contact-link {
    color: white !important;
    font-weight: 600;
    text-decoration: none !important;
}

.stButton button {
    background: linear-gradient(90deg,#6941cf,#a044d1);
    color: white;
    border-radius: 12px;
    border: none;
    padding: 12px;
    font-weight: 600;
}

.stButton button:hover {
    background: #41218f;
    color: white;
}

</style>
""", unsafe_allow_html=True)


# ---------------- HEADER ----------------

st.markdown("""
<div style="display:flex;justify-content:space-between;
align-items:center;padding:15px 5px;flex-wrap:wrap;gap:10px;">
<div style="font-size:25px;font-weight:800;color:#5236b9;">
🤖 RAMYA AI AGENCY
</div>
<div style="color:#554c80;font-weight:600;">
AI Agents | Automation | Smart Business
</div>
</div>
""", unsafe_allow_html=True)


# ---------------- HERO ----------------

st.markdown("""
<div class="hero">
<div class="tag">🚀 FUTURE-READY BUSINESS AUTOMATION</div>

<h1>
మీ Business పనులను<br>
AI Agents తో Smart గా మార్చుకోండి!
</h1>

<p>
మీరు Business Growth పై Focus చేయండి.<br>
మీ Repetitive Tasks ను మా AI Agents చూసుకుంటాయి!
<br><br>
Customer Support, Lead Generation, Appointments,
Orders & Business Automation — అన్నీ ఒకే చోట.
</p>

<a class="main-btn" href="#contact">
మీ Business కోసం AI Agent పొందండి →
</a>
</div>
""", unsafe_allow_html=True)


# ---------------- SERVICES ----------------

st.markdown("""
<div class="section-title">🤖 మా AI Agent Services</div>
<div class="section-sub">
మీ Business లో రోజూ చేసే Repetitive Tasks ను AI తో Automate చేయండి.
</div>
""", unsafe_allow_html=True)

services = [
    ("💬", "AI Customer Support Agent",
     "24/7 Customer Queries, FAQs, Product Details, Instant Responses."),

    ("📅", "AI Appointment Agent",
     "Appointments Booking, Rescheduling, Reminders & Customer Scheduling."),

    ("🎯", "AI Lead Generation Agent",
     "Potential Customers Details Collect చేసి Automatic Follow-ups చేయడం."),

    ("🛒", "AI Order Management Agent",
     "Orders, Order Tracking, Customer Updates & Order Enquiries."),

    ("📊", "AI Business Assistant",
     "Daily Reports, Data Entry, Business Information & Repetitive Work."),

    ("📱", "AI WhatsApp Agent",
     "WhatsApp Customer Conversations, Enquiries & Automated Responses.")
]

cols = st.columns(3)

for i, item in enumerate(services):
    with cols[i % 3]:
        st.markdown(f"""
        <div class="service-card">
        <div style="font-size:35px">{item[0]}</div>
        <h3>{item[1]}</h3>
        <p>{item[2]}</p>
        </div>
        """, unsafe_allow_html=True)


# ---------------- BUSINESS INDUSTRIES ----------------

st.markdown("""
<div class="section-title">🏢 ఏ ఏ Businesses మా AI Agents ఉపయోగించుకోవచ్చు?</div>
<div class="section-sub">
Small Business అయినా Large Business అయినా,
ప్రతి Business కోసం Customized AI Automation Solutions.
</div>
""", unsafe_allow_html=True)

businesses = [
    (
        "Boutique & Clothing Stores",
        "https://images.unsplash.com/photo-1441986300917-64674bd600d8?w=600",
        "Product Enquiries, Order Booking, Size Details & Customer Follow-ups."
    ),
    (
        "Beauty Parlours & Salons",
        "https://images.unsplash.com/photo-1560066984-138dadb4c035?w=600",
        "Appointment Booking, Service Details, Reminders & Customer Support."
    ),
    (
        "Cake Shops & Bakeries",
        "https://images.unsplash.com/photo-1578985545062-69928b1d9587?w=600",
        "Cake Orders, Customization Details, Delivery Updates & Enquiries."
    ),
    (
        "Real Estate Agencies",
        "https://images.unsplash.com/photo-1560518883-ce09059eeffa?w=600",
        "Property Leads, Site Visit Scheduling, Buyer Follow-ups & FAQs."
    ),
    (
        "Dental Clinics & Hospitals",
        "https://images.unsplash.com/photo-1629909613654-28e377c37b09?w=600",
        "Appointment Scheduling, Patient Enquiries & General Information."
    ),
    (
        "Gyms & Fitness Centers",
        "https://images.unsplash.com/photo-1534438327276-14e5300c3a48?w=600",
        "Membership Enquiries, Trial Session Booking & Renewal Reminders."
    ),
    (
        "Restaurants & Cafes",
        "https://images.unsplash.com/photo-1517248135467-4c7edcad34c4?w=600",
        "Table Reservations, Menu Enquiries, Orders & Customer Support."
    ),
    (
        "Educational Institutes",
        "https://images.unsplash.com/photo-1523050854058-8df90110c9f1?w=600",
        "Course Enquiries, Admission Leads, Student FAQs & Follow-ups."
    )
]

# Horizontal scrolling business gallery

cards_html = ""

for name, img, desc in businesses:
    cards_html += f"""
    <div class="business-card" style="flex:0 0 265px;">
        <img src="{img}" alt="{name}">
        <h4>{name}</h4>
        <p>{desc}</p>
        <div style="color:#7544c8;font-size:12px;font-weight:700;">
        ✨ Customized AI Solutions
        </div>
    </div>
    """

st.markdown(f"""
<div style="
display:flex;
overflow-x:auto;
gap:18px;
padding:12px 5px 25px;
scroll-snap-type:x mandatory;">
{cards_html}
</div>
""", unsafe_allow_html=True)


# ---------------- WHY CHOOSE US ----------------

st.markdown("""
<div class="section-title">💜 Why Choose Ramya AI Agency?</div>
<div class="section-sub">
మీ Business Success కోసం Smart Automation.
</div>
""", unsafe_allow_html=True)

benefits = [
    ("⏰", "Save Time", "రోజూ చేసే Repetitive Work తగ్గించండి."),
    ("💰", "Reduce Costs", "Manual Workload తగ్గించుకునే అవకాశం."),
    ("⚡", "Faster Responses", "Customer Enquiries కు వేగంగా సమాధానాలు."),
    ("📈", "Business Growth", "Leads & Customer Follow-ups మెరుగుపరచండి.")
]

cols = st.columns(4)

for i, (emoji, title, desc) in enumerate(benefits):
    with cols[i]:
        st.markdown(f"""
        <div class="benefit">
        <div style="font-size:30px">{emoji}</div>
        <h3>{title}</h3>
        <p style="font-size:13px;color:#696980">{desc}</p>
        </div>
        """, unsafe_allow_html=True)


# ---------------- HOW IT WORKS ----------------

st.markdown("""
<div class="section-title">⚙️ How It Works?</div>
<div class="section-sub">మీ Business కు AI Agent ఎలా అందుతుంది?</div>
""", unsafe_allow_html=True)

steps = [
    ("01", "Understand Your Business",
     "ముందుగా మీ Business & Daily Tasks గురించి తెలుసుకుంటాం."),
    ("02", "Build Your AI Agent",
     "మీ Requirements ఆధారంగా Customized AI Agent Build చేస్తాం."),
    ("03", "Test & Integrate",
     "Agent ను Test చేసి అవసరమైన Tools తో Integrate చేస్తాం."),
    ("04", "Launch & Support",
     "మీ Business లో AI Automation ను అమలు చేసి Support అందిస్తాం.")
]

cols = st.columns(4)

for i, (num, title, desc) in enumerate(steps):
    with cols[i]:
        st.markdown(f"""
        <div class="service-card" style="text-align:center;">
        <div style="font-size:35px;color:#a044d1;font-weight:800">
        {num}
        </div>
        <h3>{title}</h3>
        <p>{desc}</p>
        </div>
        """, unsafe_allow_html=True)


# ---------------- CTA ----------------

st.markdown("""
<div class="hero" style="padding:40px 20px;margin-top:45px;">
<h1 style="font-size:32px;">
మీ Business లో ఇంకా Manual Work చేస్తున్నారా?
</h1>
<p>
It's Time to Work Smarter, Not Harder! 🚀
<br>
ఈరోజే మీ Business కోసం AI Agent గురించి మాట్లాడండి.
</p>
<a href="#contact" class="main-btn">
Get Your Custom AI Agent →
</a>
</div>
""", unsafe_allow_html=True)


# ---------------- CONTACT FORM ----------------

st.markdown('<div id="contact"></div>', unsafe_allow_html=True)

st.markdown("""
<div class="section-title">📞 Let's Automate Your Business!</div>
<div class="section-sub">
మీ Business Details మాకు పంపండి.
మీ Requirements ఆధారంగా Suitable AI Agent గురించి మాట్లాడుకుందాం.
</div>
""", unsafe_allow_html=True)

with st.form("business_enquiry"):
    name = st.text_input("మీ పేరు / Your Name")
    business = st.selectbox(
        "మీ Business Type",
        [
            "Boutique",
            "Beauty Parlour / Salon",
            "Cake Shop / Bakery",
            "Real Estate",
            "Dental Clinic / Hospital",
            "Gym / Fitness Center",
            "Restaurant / Cafe",
            "Educational Institute",
            "Other"
        ]
    )

    email = st.text_input("Your Email Address")
    phone = st.text_input("Your Contact Number")

    requirement = st.selectbox(
        "మీకు ఏ AI Agent కావాలి?",
        [
            "Customer Support Agent",
            "Appointment Booking Agent",
            "Lead Generation Agent",
            "Order Management Agent",
            "WhatsApp AI Agent",
            "Business Automation Agent",
            "Not Sure - Need Suggestions"
        ]
    )

    message = st.text_area(
        "మీ Business లో ఏ పనులు Automate చేయాలనుకుంటున్నారు?"
    )

    submitted = st.form_submit_button(
        "🚀 Submit Your Enquiry",
        use_container_width=True
    )

    if submitted:
        if name.strip() and phone.strip():
            st.success(
                "Thank you! మీ Enquiry వివరాలు నమోదు అయ్యాయి. "
                "దయచేసి క్రింద ఉన్న WhatsApp లేదా Phone ద్వారా మమ్మల్ని సంప్రదించండి."
            )

            inquiry = f"""Hello Ramya AI Agency!
Name: {name}
Business: {business}
Email: {email}
Phone: {phone}
Required Agent: {requirement}
Message: {message}
"""
            st.code(inquiry)
        else:
            st.error("దయచేసి మీ పేరు మరియు Contact Number ఇవ్వండి.")


# ---------------- CONTACT DETAILS ----------------

st.markdown("""
<div class="contact-box">
<h2>🤝 Let's Connect!</h2>
<p>
మీ Business ను AI తో Next Level కు తీసుకెళ్లడానికి
ఈరోజే మాతో మాట్లాడండి.
</p>

<p>📞 Phone / WhatsApp</p>
<h2>
<a class="contact-link" href="tel:8186950150">
8186950150
</a>
</h2>

<p>📧 Email</p>
<h3>
<a class="contact-link"
href="mailto:chekkaramya23@gmail.com">
chekkaramya23@gmail.com
</a>
</h3>

<a class="main-btn"
href="https://wa.me/918186950150?text=Hi%20Ramya%2C%20I%20am%20interested%20in%20AI%20Agents%20for%20my%20business."
target="_blank">
💬 Chat on WhatsApp
</a>
</div>
""", unsafe_allow_html=True)


# ---------------- FOOTER ----------------

st.markdown("""
<div style="text-align:center;padding:30px 5px;color:#77758f;">
<h3 style="color:#5236b9;">🤖 RAMYA AI AGENCY</h3>
<p>Smart AI Solutions for Smarter Businesses.</p>
<p>Built with ❤️ | AI Agents | Business Automation</p>
<p>© 2026 Ramya AI Agency. All Rights Reserved.</p>
</div>
""", unsafe_allow_html=True)
