
import streamlit as st
from urllib.parse import quote

# ==========================================
# PAGE CONFIG
# ==========================================

st.set_page_config(
    page_title="RAMYA AI AGENCY | AI Business Automation",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&family=Noto+Sans+Telugu:wght@300;400;500;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Poppins', 'Noto Sans Telugu', sans-serif;
}

.stApp {
    background: #f7f7ff;
}

header, footer {
    visibility: hidden;
}

.block-container {
    padding-top: 1rem;
    padding-bottom: 2rem;
    max-width: 1350px;
}

.hero {
    background: linear-gradient(120deg,#17134d,#5836bd,#a044d1);
    padding: 60px 25px;
    border-radius: 25px;
    text-align: center;
    color: white;
    box-shadow: 0 15px 40px rgba(75,40,150,.18);
}

.hero h1 {
    color: white;
    font-size: 42px;
    font-weight: 800;
    line-height: 1.5;
}

.hero p {
    color: #f0eaff;
    font-size: 17px;
    line-height: 2;
}

.tag {
    display: inline-block;
    padding: 9px 20px;
    border: 1px solid #ffffff66;
    background: #ffffff22;
    border-radius: 30px;
    color: white;
}

.section-title {
    text-align: center;
    color: #392477;
    font-size: 30px;
    font-weight: 800;
    margin-top: 50px;
}

.section-sub {
    text-align: center;
    color: #77758d;
    margin-bottom: 30px;
    line-height: 1.8;
}

.stButton button, .stFormSubmitButton button {
    background: linear-gradient(90deg,#6541c5,#a044d1);
    color: white;
    border: none;
    border-radius: 12px;
    font-weight: 600;
    min-height: 45px;
}

.stButton button:hover, .stFormSubmitButton button:hover {
    color: white;
    background: #43228e;
}

.stTextInput input, .stTextArea textarea {
    border-radius: 10px;
}

.service-card {
    background: white;
    padding: 22px;
    border-radius: 17px;
    border: 1px solid #e8e1ff;
    box-shadow: 0 6px 20px #3620780c;
    min-height: 205px;
    margin-bottom: 15px;
}

.service-card h3 {
    color: #5633ad;
    font-size: 19px;
}

.service-card p {
    color: #6c6b80;
    line-height: 1.8;
    font-size: 14px;
}

.business-title {
    color: #5236b9;
    font-size: 17px;
    font-weight: 700;
}

.benefit {
    background: linear-gradient(140deg,#eeeaff,#fff0f7);
    padding: 22px 12px;
    border-radius: 17px;
    text-align: center;
    min-height: 150px;
    margin-bottom: 12px;
}

.benefit h4 {
    color: #5236b9;
}

.contact-box {
    background: linear-gradient(120deg,#21164f,#6841bd);
    padding: 40px 20px;
    border-radius: 23px;
    text-align: center;
    color: white;
}

.contact-box h2, .contact-box h3 {
    color: white;
}

.contact-box p {
    color: #eee8ff;
}

.contact-box a {
    color: white !important;
    text-decoration: none;
    font-weight: 600;
}

.step-number {
    color: #a044d1;
    font-size: 35px;
    font-weight: 800;
}

.footer {
    text-align: center;
    padding: 30px 10px;
    color: #77758d;
}

@media(max-width:700px) {
    .hero {
        padding: 35px 15px;
    }
    .hero h1 {
        font-size: 27px;
    }
    .hero p {
        font-size: 14px;
    }
    .section-title {
        font-size: 23px;
    }
}
</style>
""", unsafe_allow_html=True)


# ==========================================
# HEADER
# ==========================================

header1, header2 = st.columns([2, 1])

with header1:
    st.markdown("""
    <h2 style="color:#5633ad;font-weight:800;margin-bottom:0;">
    🤖 RAMYA AI AGENCY
    </h2>
    <p style="color:#77758d;margin-top:0;">
    Smart AI Solutions for Smarter Businesses
    </p>
    """, unsafe_allow_html=True)

with header2:
    st.markdown("""
    <p style="text-align:right;color:#5633ad;font-weight:600;">
    AI Agents | Automation | Growth
    </p>
    """, unsafe_allow_html=True)


# ==========================================
# HERO SECTION
# ==========================================

st.markdown("""
<div class="hero">
<div class="tag">🚀 NEXT GENERATION BUSINESS AUTOMATION</div>

<h1>
మీ Business పనులను<br>
AI Agents తో Smart గా మార్చుకోండి!
</h1>

<p>
మీరు Business Growth పై Focus చేయండి.<br>
మీ Repetitive Tasks ను మా AI Agents Automate చేస్తాయి!
<br><br>
Customer Support • Lead Generation • Appointments<br>
Orders • WhatsApp Automation • Business Operations
</p>
</div>
""", unsafe_allow_html=True)

st.write("")

c1, c2, c3 = st.columns([1, 1, 1])

with c2:
    if st.button("🚀 GET YOUR AI AGENT", use_container_width=True):
        st.session_state.show_contact = True
        st.info("Please scroll down to the Contact Form.")


# ==========================================
# AI AGENT SERVICES
# ==========================================

st.markdown("""
<div class="section-title">
🤖 మా AI Agent Services
</div>
<div class="section-sub">
మీ Business లో రోజూ చేసే Repetitive Tasks ను AI తో Automate చేయండి.
</div>
""", unsafe_allow_html=True)

services = [
    ("💬", "AI Customer Support Agent",
     "24/7 Customer Queries, FAQs, Product Details & Instant Responses."),

    ("📅", "AI Appointment Agent",
     "Appointment Booking, Rescheduling, Reminders & Scheduling."),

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

for i, (emoji, title, desc) in enumerate(services):
    with cols[i % 3]:
        st.markdown(f"""
        <div class="service-card">
        <div style="font-size:35px;">{emoji}</div>
        <h3>{title}</h3>
        <p>{desc}</p>
        </div>
        """, unsafe_allow_html=True)


# ==========================================
# BUSINESS INDUSTRIES WITH IMAGES
# ==========================================

st.markdown("""
<div class="section-title">
🏢 ఏ ఏ Businesses మా AI Agents ఉపయోగించుకోవచ్చు?
</div>
<div class="section-sub">
Boutique నుంచి Hospitals వరకు ప్రతి Business కోసం
Customized AI Automation Solutions.
</div>
""", unsafe_allow_html=True)

businesses = [
    {
        "name": "Boutique & Clothing Stores",
        "image": "https://images.unsplash.com/photo-1441986300917-64674bd600d8?w=700",
        "desc": "Product Enquiries, Size Details, Order Booking & Customer Follow-ups.",
        "agent": "AI Shopping Assistant"
    },
    {
        "name": "Beauty Parlours & Salons",
        "image": "https://images.unsplash.com/photo-1560066984-138dadb4c035?w=700",
        "desc": "Appointment Booking, Service Details & Customer Reminders.",
        "agent": "AI Appointment Agent"
    },
    {
        "name": "Cake Shops & Bakeries",
        "image": "https://images.unsplash.com/photo-1578985545062-69928b1d9587?w=700",
        "desc": "Cake Orders, Customization, Delivery Updates & Enquiries.",
        "agent": "AI Order Agent"
    },
    {
        "name": "Real Estate Agencies",
        "image": "https://images.unsplash.com/photo-1560518883-ce09059eeffa?w=700",
        "desc": "Property Leads, Site Visit Booking & Buyer Follow-ups.",
        "agent": "AI Lead Generation Agent"
    },
    {
        "name": "Dental Clinics & Hospitals",
        "image": "https://images.unsplash.com/photo-1629909613654-28e377c37b09?w=700",
        "desc": "Appointment Scheduling, General Patient Enquiries & Reminders.",
        "agent": "AI Healthcare Reception Agent"
    },
    {
        "name": "Gyms & Fitness Centers",
        "image": "https://images.unsplash.com/photo-1534438327276-14e5300c3a48?w=700",
        "desc": "Membership Enquiries, Trial Booking & Renewal Reminders.",
        "agent": "AI Membership Agent"
    },
    {
        "name": "Restaurants & Cafes",
        "image": "https://images.unsplash.com/photo-1517248135467-4c7edcad34c4?w=700",
        "desc": "Table Reservations, Menu Enquiries & Order Support.",
        "agent": "AI Restaurant Assistant"
    },
    {
        "name": "Educational Institutes",
        "image": "https://images.unsplash.com/photo-1523050854058-8df90110c9f1?w=700",
        "desc": "Course Enquiries, Admission Leads & Student FAQs.",
        "agent": "AI Admission Agent"
    }
]

for start in range(0, len(businesses), 4):
    cols = st.columns(4)

    for col, item in zip(cols, businesses[start:start + 4]):
        with col:
            with st.container(border=True):

                st.image(
                    item["image"],
                    use_container_width=True
                )

                st.markdown(
                    f'<div class="business-title">{item["name"]}</div>',
                    unsafe_allow_html=True
                )

                st.write(item["desc"])
                st.caption("✨ " + item["agent"])


# ==========================================
# WHY CHOOSE US
# ==========================================

st.markdown("""
<div class="section-title">
💜 Why Choose RAMYA AI AGENCY?
</div>
<div class="section-sub">
మీ Business Success కోసం Smart Automation Solutions.
</div>
""", unsafe_allow_html=True)

benefits = [
    ("⏰", "Save Time",
     "రోజూ చేసే Repetitive Work తగ్గించండి."),
    ("💰", "Reduce Manual Work",
     "Manual Workload తగ్గించుకునే అవకాశం."),
    ("⚡", "Faster Responses",
     "Customer Enquiries కు వేగంగా సమాధానాలు."),
    ("📈", "Business Growth",
     "Leads & Customer Follow-ups మెరుగుపరచండి.")
]

cols = st.columns(4)

for col, (emoji, title, desc) in zip(cols, benefits):
    with col:
        st.markdown(f"""
        <div class="benefit">
        <div style="font-size:32px;">{emoji}</div>
        <h4>{title}</h4>
        <p style="font-size:13px;color:#696980;">{desc}</p>
        </div>
        """, unsafe_allow_html=True)


# ==========================================
# HOW IT WORKS
# ==========================================

st.markdown("""
<div class="section-title">
⚙️ How It Works?
</div>
<div class="section-sub">
మీ Business కు Customized AI Agent ఎలా అందుతుంది?
</div>
""", unsafe_allow_html=True)

steps = [
    ("01", "Understand Your Business",
     "మీ Business & Daily Tasks గురించి తెలుసుకుంటాం."),
    ("02", "Build Your AI Agent",
     "మీ Requirements ఆధారంగా AI Agent Build చేస్తాం."),
    ("03", "Test & Integrate",
     "Agent ను Test చేసి అవసరమైన Tools తో Integrate చేస్తాం."),
    ("04", "Launch & Support",
     "మీ Business లో AI Automation ను అమలు చేస్తాం.")
]

cols = st.columns(4)

for col, (number, title, desc) in zip(cols, steps):
    with col:
        with st.container(border=True):
            st.markdown(
                f'<div class="step-number">{number}</div>',
                unsafe_allow_html=True
            )
            st.markdown(f"**{title}**")
            st.write(desc)


# ==========================================
# CALL TO ACTION
# ==========================================

st.markdown("""
<div class="hero" style="margin-top:40px;padding:45px 20px;">
<h1 style="font-size:32px;">
Still Doing Everything Manually?
</h1>
<p>
It's Time to Work Smarter, Not Harder! 🚀<br>
ఈరోజే మీ Business కోసం AI Agent గురించి మాట్లాడండి.
</p>
</div>
""", unsafe_allow_html=True)


# ==========================================
# CONTACT FORM
# ==========================================

st.markdown("""
<div class="section-title" id="contact">
📞 Let's Automate Your Business!
</div>
<div class="section-sub">
మీ Business Details మాకు పంపండి.
మీ Requirements ఆధారంగా Suitable AI Agent సూచిస్తాం.
</div>
""", unsafe_allow_html=True)

with st.form("business_enquiry"):

    name = st.text_input(
        "మీ పేరు / Your Name",
        placeholder="Enter your name"
    )

    business = st.selectbox(
        "మీ Business Type / Business Category",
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

    email = st.text_input(
        "Your Email Address",
        placeholder="example@gmail.com"
    )

    phone = st.text_input(
        "Your Contact Number",
        placeholder="Enter mobile number"
    )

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
        "మీ Business లో ఏ పనులు Automate చేయాలనుకుంటున్నారు?",
        placeholder="Tell us about your requirements..."
    )

    submitted = st.form_submit_button(
        "🚀 Submit Enquiry",
        use_container_width=True
    )

    if submitted:

        if not name.strip() or not phone.strip():
            st.error(
                "దయచేసి మీ పేరు మరియు Contact Number ఇవ్వండి."
            )

        else:

            inquiry = f"""
Hello RAMYA AI AGENCY!

Name: {name}
Business: {business}
Email: {email}
Phone: {phone}
Required Agent: {requirement}
Message: {message}
"""

            whatsapp_url = (
                "https://wa.me/918186950150?text="
                + quote(inquiry)
            )

            st.success(
                "Thank you! మీ Enquiry Details సిద్ధంగా ఉన్నాయి."
            )

            st.info(
                "మీ Enquiry ను WhatsApp ద్వారా పంపడానికి క్రింది Button Click చేయండి."
            )

            st.link_button(
                "💬 Send Enquiry on WhatsApp",
                whatsapp_url,
                use_container_width=True
            )


# ==========================================
# CONTACT DETAILS
# ==========================================

st.markdown("""
<div class="section-title">
🤝 Let's Connect!
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="contact-box">

<h2>🤖 RAMYA AI AGENCY</h2>

<p>
మీ Business ను AI తో Next Level కు తీసుకెళ్లడానికి
ఈరోజే మాతో మాట్లాడండి.
</p>

<p>📞 Phone / WhatsApp</p>

<h2>
<a href="tel:8186950150">8186950150</a>
</h2>

<p>📧 Email Address</p>

<h3>
<a href="mailto:chekkaramya23@gmail.com">
chekkaramya23@gmail.com
</a>
</h3>

<p>
Automate Smart. Grow Faster.
</p>

</div>
""", unsafe_allow_html=True)

st.write("")

left, middle, right = st.columns([1, 2, 1])

with middle:
    st.link_button(
        "💬 Chat With Us on WhatsApp",
        "https://wa.me/918186950150",
        use_container_width=True
    )


# ==========================================
# FOOTER
# ==========================================

st.markdown("""
<div class="footer">

<h3 style="color:#5633ad;">🤖 RAMYA AI AGENCY</h3>

<p>Automate Smart. Grow Faster.</p>

<p>
AI Agents | Business Automation | Smart Solutions
</p>

<p>
© 2026 RAMYA AI AGENCY. All Rights Reserved.
</p>

</div>
""", unsafe_allow_html=True)
