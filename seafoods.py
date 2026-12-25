
import streamlit as st
from urllib.parse import quote

# ==========================================
# PAGE SETTINGS
# ==========================================

st.set_page_config(
    page_title="SRR Sea Foods | Fresh From The Sea",
    page_icon="🌊",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ==========================================
# IMAGE LINKS
# ==========================================

SEA_IMAGE = "https://assets.zeezest.com/images/PROD_Baruva_1693803762737_thumb_800.jpeg"

VILLAGE_IMAGE = "https://images.trvl-media.com/place/6139951/23225af3-31d9-4ee7-b0ce-95278336b956.jpg"

FISH_IMAGE = "https://s3.divcom.com/www.seafoodsource.com/images/af72e84396debb57fb15800bb65c9251.jpg"

PRAWN_IMAGE = "https://apollocoral.com/assets/prawns-shrimp-NtST26dR.jpg"

CRAB_IMAGE = "https://www.naavfresh.com/products/Mudcrab.webp"

# ==========================================
# CUSTOM DESIGN
# ==========================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Poppins', sans-serif;
}

.stApp {
    background: #f3fbf8;
}

.block-container {
    max-width: 1250px;
    padding-top: 1rem;
    padding-bottom: 2rem;
}

#MainMenu, footer, header {
    visibility: hidden;
}

/* HEADER */

.brand {
    text-align: center;
    padding: 15px;
    background: #ffffff;
    border-radius: 15px;
    margin-bottom: 20px;
}

.brand h1 {
    color: #087e8b;
    font-size: 32px;
    font-weight: 800;
    margin: 0;
}

.brand p {
    color: #66817c;
    margin: 0;
}

/* HERO */

.hero {
    background:
    linear-gradient(rgba(0,45,60,0.50), rgba(0,45,60,0.55)),
    url("https://assets.zeezest.com/images/PROD_Baruva_1693803762737_thumb_800.jpeg");

    background-size: cover;
    background-position: center;
    border-radius: 24px;
    padding: 100px 25px;
    text-align: center;
    color: white;
}

.hero h1 {
    color: white;
    font-size: 52px;
    font-weight: 800;
}

.hero p {
    color: white;
    font-size: 19px;
}

.hero-tag {
    background: #b9e769;
    color: #174b3b;
    padding: 9px 20px;
    border-radius: 30px;
    font-weight: 700;
}

/* SECTION HEADINGS */

.section-title {
    text-align: center;
    font-size: 34px;
    font-weight: 800;
    color: #086b69;
    margin-top: 35px;
}

.section-sub {
    text-align: center;
    color: #67827b;
    font-size: 15px;
    margin-bottom: 25px;
}

/* PRODUCT CARDS */

.product {
    background: white;
    border-radius: 18px;
    padding: 16px;
    box-shadow: 0 5px 18px rgba(0,80,70,0.09);
    text-align: center;
    min-height: 180px;
    border-bottom: 5px solid #70b85a;
}

.product h3 {
    color: #086b69;
    font-size: 23px;
}

.product p {
    color: #687b76;
    font-size: 14px;
}

.price {
    color: #e58b24;
    font-weight: 800;
    font-size: 20px;
}

/* VILLAGE SECTION */

.village {
    background: #e0f2e8;
    padding: 28px;
    border-radius: 20px;
    color: #245e4d;
}

/* INFO CARDS */

.info {
    background: white;
    border-radius: 15px;
    padding: 22px;
    text-align: center;
    min-height: 140px;
    box-shadow: 0 4px 15px rgba(0,0,0,0.05);
}

.info h3 {
    color: #087e8b;
}

/* CONTACT */

.contact {
    background: linear-gradient(120deg,#075c66,#079b91);
    padding: 40px 20px;
    color: white;
    border-radius: 22px;
    text-align: center;
}

.contact h1, .contact h2, .contact p {
    color: white;
}

.footer {
    text-align: center;
    color: #66817c;
    padding: 20px;
}

a {
    color: #078b72;
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# HEADER
# ==========================================

st.markdown("""
<div class="brand">
<h1>🌊 SRR SEA FOODS</h1>
<p>Fresh From The Sea • Straight To You</p>
</div>
""", unsafe_allow_html=True)

# ==========================================
# HERO SECTION
# ==========================================

st.markdown("""
<div class="hero">
<span class="hero-tag">🐟 FRESH SEAFOOD EVERY DAY</span>

<h1>SRR SEA FOODS</h1>

<p>Pure Freshness From Our Coastal Village</p>

<p>Fresh Fish | Fresh Prawns | Fresh Crabs</p>

<p>Bringing The Freshness Of The Sea To Your Home</p>
</div>
""", unsafe_allow_html=True)

st.write("")

# ==========================================
# INTRODUCTION
# ==========================================

st.markdown("""
<div class="section-title">
🌴 Welcome To Our Coastal World
</div>

<div class="section-sub">
A Village-Based Seafood Business With A Love For Freshness
</div>
""", unsafe_allow_html=True)

c1, c2 = st.columns([1.1, 1])

with c1:
    st.image(VILLAGE_IMAGE, use_container_width=True)

with c2:
    st.markdown("""
    <div class="village">
    <h2>Freshness From The Sea 🌊</h2>

    <p>
    Welcome to SRR SEA FOODS, located in Tallapalem village,
    Machilipatnam, Andhra Pradesh.
    </p>

    <p>
    Surrounded by the natural beauty of coastal village life,
    we bring you fresh seafood products including fish,
    prawns and crabs.
    </p>

    <p>
    Our focus is simple: Fresh products, good quality,
    customer satisfaction and reliable supply.
    </p>

    <h3>❤️ Freshness Is Our Promise!</h3>
    </div>
    """, unsafe_allow_html=True)

# ==========================================
# SEA VIEW
# ==========================================

st.markdown("""
<div class="section-title">
🌊 The Beauty Of Coastal Life
</div>
<div class="section-sub">
Inspired By The Sea, Our Village And The People Who Bring Us Fresh Seafood
</div>
""", unsafe_allow_html=True)

st.image(SEA_IMAGE, use_container_width=True)

# ==========================================
# PRODUCTS
# ==========================================

st.markdown("""
<div class="section-title">
🐟 Our Fresh Seafood Collection
</div>

<div class="section-sub">
Fresh Fish, Delicious Prawns And Quality Crabs
</div>
""", unsafe_allow_html=True)

p1, p2, p3 = st.columns(3)

with p1:
    st.image(CRAB_IMAGE, use_container_width=True)

    st.markdown("""
    <div class="product">
    <h3>🦀 Fresh Crabs</h3>
    <p>Quality crabs for seafood lovers and bulk buyers.</p>
    <div class="price">₹700 / KG</div>
    </div>
    """, unsafe_allow_html=True)

with p2:
    st.image(FISH_IMAGE, use_container_width=True)

    st.markdown("""
    <div class="product">
    <h3>🐟 Fresh Fish</h3>
    <p>Different varieties of fresh fish available.</p>
    <div class="price">Price Based On Fish Type</div>
    </div>
    """, unsafe_allow_html=True)

with p3:
    st.image(PRAWN_IMAGE, use_container_width=True)

    st.markdown("""
    <div class="product">
    <h3>🦐 Fresh Prawns</h3>
    <p>Quality prawns for regular and bulk supply.</p>
    <div class="price">₹300 / KG</div>
    </div>
    """, unsafe_allow_html=True)

# ==========================================
# OUR SEAFOOD SERVICES
# ==========================================

st.markdown("""
<div class="section-title">
🚚 Our Services
</div>
<div class="section-sub">
From Our Coastal Village To Your Destination
</div>
""", unsafe_allow_html=True)

s1, s2, s3 = st.columns(3)

with s1:
    st.image(FISH_IMAGE, use_container_width=True)
    st.markdown("### 🐟 Fresh Seafood Supply")
    st.write("Fresh fish, prawns and crabs for customers and businesses.")

with s2:
    st.image(PRAWN_IMAGE, use_container_width=True)
    st.markdown("### 📦 Bulk Orders")
    st.write("Orders available according to your required quantity.")

with s3:
    st.image(SEA_IMAGE, use_container_width=True)
    st.markdown("### 🚛 Seafood Exports")
    st.write("Supply and export coordination across Andhra Pradesh and Telangana.")

# ==========================================
# VILLAGE LIFE
# ==========================================

st.markdown("""
<div class="section-title">
🌴 Our Village, Our Freshness
</div>

<div class="section-sub">
A Simple Coastal Lifestyle Connected To The Sea
</div>
""", unsafe_allow_html=True)

st.image(VILLAGE_IMAGE, use_container_width=True)

st.markdown("""
<div class="village">
<h2>From The Coastal Village Of Tallapalem ❤️</h2>
<p>
We are proud of our village roots and our connection to the seafood
business. We believe in providing quality seafood with care,
honesty and dedication.
</p>
<p>
Our goal is to bring the freshness and natural goodness of seafood
to customers across Andhra Pradesh and Telangana.
</p>
</div>
""", unsafe_allow_html=True)

# ==========================================
# WHY CHOOSE US
# ==========================================

st.markdown("""
<div class="section-title">
💚 Why Choose SRR Sea Foods?
</div>
""", unsafe_allow_html=True)

w1, w2, w3, w4 = st.columns(4)

items = [
    ("🐟", "Fresh Products", "Focus on freshness and quality"),
    ("🦀", "Seafood Variety", "Fish, prawns and crabs"),
    ("📦", "Bulk Orders", "Flexible order quantities"),
    ("🚚", "Wide Supply", "Andhra Pradesh and Telangana")
]

for col, item in zip([w1,w2,w3,w4], items):
    with col:
        st.markdown(f"""
        <div class="info">
        <h2>{item[0]}</h2>
        <h3>{item[1]}</h3>
        <p>{item[2]}</p>
        </div>
        """, unsafe_allow_html=True)

# ==========================================
# ORDER PROCESS
# ==========================================

st.markdown("""
<div class="section-title">
📦 How To Order
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="village">

### Step 1️⃣ – Choose Your Seafood
Select fish, prawns, crabs or mixed seafood.

### Step 2️⃣ – Tell Us Your Quantity
Let us know how many kilograms you require.

### Step 3️⃣ – Book One Day In Advance
Please inform us at least one day before your required delivery.

### Step 4️⃣ – Confirm Your Location
Share your delivery location and required time.

### Step 5️⃣ – Contact Our Team
We will coordinate your seafood order.

</div>
""", unsafe_allow_html=True)

# ==========================================
# WHATSAPP ORDER FORM
# ==========================================

st.markdown("""
<div class="section-title">
📲 Place Your Seafood Enquiry
</div>
<div class="section-sub">
Tell us what you need. We are happy to help!
</div>
""", unsafe_allow_html=True)

with st.form("order_form"):

    name = st.text_input("Your Name")

    mobile = st.text_input("Your Mobile Number")

    product = st.selectbox(
        "Choose Seafood",
        ["Fresh Fish", "Fresh Prawns", "Fresh Crabs", "Mixed Seafood"]
    )

    quantity = st.text_input("Required Quantity (KG)")

    location = st.text_input("Your Delivery Location")

    delivery_date = st.text_input(
        "Required Delivery Date"
    )

    requirements = st.text_area("Additional Requirements")

    submitted = st.form_submit_button(
        "Send Enquiry On WhatsApp"
    )

    if submitted:

        if name and mobile and quantity and location:

            message = f"""
Hello SRR Sea Foods!

I want to place a seafood enquiry.

Name: {name}
Mobile: {mobile}
Product: {product}
Quantity: {quantity} KG
Location: {location}
Required Date: {delivery_date}
Requirements: {requirements}

Please contact me.
"""

            whatsapp_url = (
                "https://wa.me/918247547402?text="
                + quote(message)
            )

            st.success("Your enquiry is ready!")

            st.markdown(
                f'<a href="{whatsapp_url}" target="_blank">'
                '<button style="background:#20b95b;color:white;'
                'padding:14px 25px;border:0;border-radius:12px;'
                'font-weight:bold;cursor:pointer;">'
                '💬 Open WhatsApp To Send Order</button></a>',
                unsafe_allow_html=True
            )

        else:
            st.warning("Please fill in your name, mobile, quantity and location.")

# ==========================================
# CONTACT
# ==========================================

st.markdown("""
<div class="contact">

<h1>🌊 SRR SEA FOODS</h1>

<h2>Freshness From Our Village To Your Table!</h2>

<p>Owner: Naveen Teja</p>

<p>📍 Tallapalem Village, Machilipatnam</p>

<p>📞 8247547402</p>

<p>🐟 Fish | 🦐 Prawns | 🦀 Crabs</p>

<p>📦 Andhra Pradesh | Telangana</p>

<h3>Thank You For Choosing SRR Sea Foods ❤️</h3>

</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="footer">
🌊 SRR SEA FOODS | Freshness • Quality • Trust
<br>
Made With ❤️ In Machilipatnam
</div>
""", unsafe_allow_html=True)