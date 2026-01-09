import streamlit as st
from db import add_contact, search_contacts, delete_contact, list_contacts

# ----------- PAGE CONFIGURATION -----------
st.set_page_config(
    page_title="Contact Book App",
    page_icon="📇",
    layout="centered",
    initial_sidebar_state="expanded"
)

# ----------- CUSTOM STYLES -----------
st.markdown("""
<style>
    .main {
        background-color: #f0f2f6;
    }
    .stButton>button {
        background-color: #4a90e2;
        color: white;
        font-weight: bold;
        height: 40px;
        width: 150px;
        border-radius: 8px;
        border: None;
    }
    .stTextInput>div>div>input {
        height: 40px;
    }
</style>
""", unsafe_allow_html=True)

# ----------- HEADER -----------
st.title("📇 My Contact Book")
st.markdown("Manage your contacts easily and efficiently!")

st.markdown("---")

# ----------- BUTTON FOR LATEST NEWS -----------
st.subheader("Press the button to get the latest contacts:")
if st.button("Get Latest Contacts"):
    contacts = list_contacts()
    if contacts:
        st.success("✅ Contacts fetched successfully!")
        for contact in contacts:
            st.info(f"**ID:** {contact[0]} | **Name:** {contact[1]} | **Phone:** {contact[2]} | **Email:** {contact[3]}")
    else:
        st.warning("No contacts found.")

st.markdown("---")

# ----------- ADD NEW CONTACT -----------
st.subheader("Add a New Contact")
with st.form("add_contact_form"):
    name = st.text_input("Name")
    phone = st.text_input("Phone")
    email = st.text_input("Email (Optional)")
    submitted = st.form_submit_button("Add Contact")
    if submitted:
        if name and phone:
            success = add_contact(name, phone, email)
            if success:
                st.success(f"Contact {name} added successfully!")
            else:
                st.error("Failed to add contact. Check the database connection.")
        else:
            st.error("Name and Phone are required!")

st.markdown("---")

# ----------- SEARCH CONTACTS -----------
st.subheader("Search Contacts")
search_keyword = st.text_input("Enter Name, Phone, or Email to search:")
if st.button("Search"):
    results = search_contacts(search_keyword)
    if results:
        st.success(f"Found {len(results)} contact(s):")
        for contact in results:
            st.info(f"**ID:** {contact[0]} | **Name:** {contact[1]} | **Phone:** {contact[2]} | **Email:** {contact[3]}")
    else:
        st.warning("No contacts matched your search.")

st.markdown("---")

# ----------- DELETE CONTACT -----------
st.subheader("Delete Contact")
contact_id = st.number_input("Enter Contact ID to delete:", min_value=1, step=1)
if st.button("Delete Contact"):
    if delete_contact(contact_id):
        st.success(f"Contact ID {contact_id} deleted successfully!")
    else:
        st.error("Failed to delete contact. Check if the ID exists.")
