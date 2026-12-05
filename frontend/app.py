import streamlit as st
from datetime import date, datetime, time
import pandas as pd

# ------------------------------------------------------------
# Sharda Hospital - Streamlit website starter
# Replace demo contact details, doctors, departments and address
# with verified information before publishing.
# ------------------------------------------------------------

st.set_page_config(
    page_title="Sharda Hospital | Compassionate Care",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@600;700;800&display=swap');
:root { --navy:#12304a; --teal:#087e8b; --mint:#eaf7f5; --ink:#243746; }
html, body, [class*="css"] { font-family:'DM Sans',sans-serif; }
.stApp { background:#f6fafb; color:var(--ink); }
.block-container { padding-top:1.2rem; max-width:1200px; }
section[data-testid="stSidebar"] { background:#eff8f7; }
.hero {
  background:linear-gradient(115deg,rgba(8,55,77,.94),rgba(8,126,139,.84)),
  url('https://images.unsplash.com/photo-1586773860418-d37222d8fce3?auto=format&fit=crop&w=1800&q=85');
  background-size:cover; background-position:center;
  padding:4.2rem 3rem; border-radius:24px; color:white; margin:1rem 0 1.6rem;
}
.hero h1 {font-family:Manrope,sans-serif;font-size:clamp(2.2rem,5vw,4rem);line-height:1.08;color:white;margin:0 0 1rem;}
.hero p {font-size:1.15rem;max-width:650px;color:#e7f5f5;}
.eyebrow {letter-spacing:.14em;text-transform:uppercase;font-size:.78rem;font-weight:700;color:#a8e8df;}
.section-title {font-family:Manrope,sans-serif;color:#12304a;font-size:1.8rem;font-weight:800;margin:1.2rem 0 .35rem;}
.subtle {color:#607481;}
.info-card {background:white;border:1px solid #e2ecef;border-radius:18px;padding:1.25rem;height:100%;box-shadow:0 5px 20px rgba(18,48,74,.045);}
.info-card h3 {color:#12304a;margin:.2rem 0 .5rem;font-family:Manrope,sans-serif;}
.pill {display:inline-block;background:#dff3f0;color:#087e8b;padding:.35rem .7rem;border-radius:999px;font-size:.8rem;font-weight:700;}
div.stButton > button, div.stFormSubmitButton > button {
 background:#087e8b;color:white;border:0;border-radius:10px;font-weight:700;min-height:2.8rem;
}
div.stButton > button:hover, div.stFormSubmitButton > button:hover {background:#066b75;color:white;border:0;}
[data-testid="stMetric"] {background:white;padding:1rem;border-radius:14px;border:1px solid #e2ecef;}
footer {visibility:hidden;}
</style>
""", unsafe_allow_html=True)

# Header / navigation
left, right = st.columns([2, 1])
with left:
    st.markdown("## 🏥 **SHARDA HOSPITAL**")
    st.caption("Care • Compassion • Commitment")
with right:
    st.markdown("<div style='text-align:right;padding-top:12px'><span class='pill'>24/7 Emergency Support</span></div>", unsafe_allow_html=True)

tabs = st.tabs(["Home", "About Us", "Departments", "Our Doctors", "Book Appointment", "Contact"])

# Home
with tabs[0]:
    st.markdown("""
    <div class="hero">
      <div class="eyebrow">Welcome to Sharda Hospital</div>
      <h1>Your health.<br>Our priority.</h1>
      <p>Patient-focused healthcare with experienced medical professionals, modern facilities and compassionate support at every step.</p>
    </div>
    """, unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    for col, icon, heading, desc in [
        (c1,"🩺","Expert Care","Consultation and care across multiple medical specialties."),
        (c2,"🤝","Patient First","Clear communication, respect and support for every patient."),
        (c3,"🚑","Emergency Enquiries","Contact the hospital directly for urgent assistance.")
    ]:
        with col:
            st.markdown(f"<div class='info-card'><div style='font-size:2rem'>{icon}</div><h3>{heading}</h3><p class='subtle'>{desc}</p></div>", unsafe_allow_html=True)
    st.markdown("<div class='section-title'>Healthcare services</div><p class='subtle'>Explore departments, meet the care team, or send an appointment request.</p>", unsafe_allow_html=True)
    d1,d2,d3,d4 = st.columns(4)
    for col, icon, name in [(d1,"❤️","Cardiology"),(d2,"🦴","Orthopedics"),(d3,"👶","Pediatrics"),(d4,"🧪","Diagnostics")]:
        with col:
            st.markdown(f"<div class='info-card' style='text-align:center'><div style='font-size:1.8rem'>{icon}</div><b>{name}</b></div>",unsafe_allow_html=True)
    st.info("Website starter template: confirm all hospital services, emergency arrangements and contact details before making this site public.")

# About
with tabs[1]:
    st.markdown("<div class='section-title'>About Sharda Hospital</div>", unsafe_allow_html=True)
    st.write("Sharda Hospital is presented here as a patient-centred healthcare website. Use this section to add the hospital's verified history, accreditation, facilities, care philosophy and service area.")
    a,b = st.columns(2)
    with a:
        st.markdown("<div class='info-card'><h3>Our mission</h3><p class='subtle'>To provide respectful, safe and accessible healthcare while keeping patients and families informed.</p></div>",unsafe_allow_html=True)
    with b:
        st.markdown("<div class='info-card'><h3>Our approach</h3><p class='subtle'>A coordinated care experience, clear communication and attention to each patient's needs.</p></div>",unsafe_allow_html=True)
    st.markdown("### Hospital information to add")
    st.write("- Verified hospital address and branch details\n- Accreditations and registrations\n- Facilities and diagnostic equipment\n- Visiting hours and patient support policies")

# Departments
with tabs[2]:
    st.markdown("<div class='section-title'>Medical Departments</div>", unsafe_allow_html=True)
    st.caption("Sample department list — edit this list to match the hospital's actual services.")
    departments = [
        ("❤️","Cardiology","Heart and cardiovascular consultations"),
        ("🦴","Orthopedics","Bone, joint and musculoskeletal care"),
        ("👶","Pediatrics","Healthcare for infants, children and adolescents"),
        ("🤰","Gynecology","Women's health consultations"),
        ("🧠","Neurology","Nervous system consultations"),
        ("🩻","Radiology","Imaging and diagnostic services"),
        ("🧪","Pathology","Laboratory testing and reports"),
        ("🩺","General Medicine","Primary medical consultation")
    ]
    for start in range(0,len(departments),2):
        x,y = st.columns(2)
        for col,item in zip((x,y),departments[start:start+2]):
            with col:
                st.markdown(f"<div class='info-card'><div style='font-size:1.8rem'>{item[0]}</div><h3>{item[1]}</h3><p class='subtle'>{item[2]}</p></div>",unsafe_allow_html=True)

# Doctors
with tabs[3]:
    st.markdown("<div class='section-title'>Our Doctors</div>", unsafe_allow_html=True)
    st.warning("Demo profiles only. Replace with real doctor names, qualifications, specialties and availability after approval.")
    doctors = [
        ("Dr. A. Sharma","General Medicine","MBBS, MD (example qualification)"),
        ("Dr. P. Mehta","Cardiology","DM Cardiology (example qualification)"),
        ("Dr. R. Patel","Orthopedics","MS Orthopedics (example qualification)")
    ]
    cols = st.columns(3)
    for col,doc in zip(cols,doctors):
        with col:
            st.markdown(f"<div class='info-card'><div style='font-size:2.2rem'>👨‍⚕️</div><h3>{doc[0]}</h3><span class='pill'>{doc[1]}</span><p class='subtle' style='margin-top:.8rem'>{doc[2]}</p></div>",unsafe_allow_html=True)

# Appointment form
with tabs[4]:
    st.markdown("<div class='section-title'>Request an Appointment</div>", unsafe_allow_html=True)
    st.write("Submit a request and the hospital team can contact you to confirm availability. This form does not confirm an appointment.")
    with st.form("appointment_request", clear_on_submit=True):
        c1,c2 = st.columns(2)
        with c1:
            patient_name = st.text_input("Patient name *")
            phone = st.text_input("Phone number *", max_chars=15)
            email = st.text_input("Email (optional)")
        with c2:
            department = st.selectbox("Department *", [d[1] for d in departments])
            preferred_date = st.date_input("Preferred date", min_value=date.today())
            preferred_time = st.selectbox("Preferred time", ["Morning","Afternoon","Evening"])
        message = st.text_area("Message (optional)", placeholder="Briefly describe the appointment request. Do not include sensitive medical details.")
        consent = st.checkbox("I agree that the hospital may contact me about this request.")
        submitted = st.form_submit_button("Send appointment request")
        if submitted:
            if not patient_name.strip() or not phone.strip() or not consent:
                st.error("Please enter the patient name and phone number, and provide consent.")
            else:
                request_record = {
                    "submitted_at": datetime.now().isoformat(timespec="seconds"),
                    "patient_name": patient_name.strip(),
                    "phone": phone.strip(),
                    "email": email.strip(),
                    "department": department,
                    "preferred_date": str(preferred_date),
                    "preferred_time": preferred_time,
                    "message": message.strip()
                }
                st.session_state.setdefault("appointment_requests", []).append(request_record)
                st.success("Your demo request has been recorded in this app session. Connect a secure backend and notify hospital staff before using this form for real patients.")
    if st.session_state.get("appointment_requests"):
        with st.expander("View demo requests (session only)"):
            st.dataframe(pd.DataFrame(st.session_state["appointment_requests"]), use_container_width=True, hide_index=True)

# Contact
with tabs[5]:
    st.markdown("<div class='section-title'>Contact Sharda Hospital</div>", unsafe_allow_html=True)
    st.warning("The details below are placeholders. Replace them with the hospital's verified contact information.")
    c1,c2 = st.columns(2)
    with c1:
        st.markdown("""
        <div class='info-card'>
          <h3>📍 Hospital address</h3>
          <p class='subtle'>Add the verified street address, city, state and PIN code.</p>
          <h3>☎️ Phone</h3><p class='subtle'>Add the official reception and emergency phone numbers.</p>
          <h3>✉️ Email</h3><p class='subtle'>Add the official hospital email address.</p>
          <h3>🕒 Visiting hours</h3><p class='subtle'>Add verified OPD and visitor timings.</p>
        </div>
        """,unsafe_allow_html=True)
    with c2:
        st.markdown("### Send an enquiry")
        with st.form("contact_enquiry", clear_on_submit=True):
            name = st.text_input("Your name")
            contact = st.text_input("Phone or email")
            topic = st.selectbox("Enquiry type",["General enquiry","Appointment","Department information","Feedback"])
            note = st.text_area("Your message")
            send = st.form_submit_button("Submit enquiry")
            if send:
                if name.strip() and contact.strip() and note.strip():
                    st.success("Demo enquiry submitted in this session. Connect a secure backend to receive enquiries.")
                else:
                    st.error("Please complete your name, contact and message.")

st.markdown("---")
st.markdown("<div style='text-align:center;color:#607481;padding:1rem'>© " + str(datetime.now().year) + " Sharda Hospital • Website starter template</div>", unsafe_allow_html=True)
