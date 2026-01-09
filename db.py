import mysql.connector
from mysql.connector import Error


def get_connection():
    """
    Connect to the MySQL database.
    Fill in your host, user, password, and database.
    """
    try:
        conn = mysql.connector.connect(
            host="localhost",      
            user="root",      
            password="test1234",  
            database="contactbook"    
        )
        return conn
    except Error as e:
        print(f"❌ Error connecting to MySQL: {e}")
        return None



def add_contact(name, phone, email=None):
    """
    Add a new contact to MySQL database.
    """
    conn = get_connection()
    if conn:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO contacts (name, phone, email) VALUES (%s, %s, %s)", (name, phone, email))
        conn.commit()
        conn.close()
        return True
    return False



def search_contacts(keyword):
    """
    Search contacts by name, phone, or email.
    Returns a list of matching contacts.
    """
    conn = get_connection()
    results = []
    if conn:
        cursor = conn.cursor()
        query = "SELECT * FROM contacts WHERE name LIKE %s OR phone LIKE %s OR email LIKE %s"
        cursor.execute(query, (f"%{keyword}%", f"%{keyword}%", f"%{keyword}%"))
        results = cursor.fetchall()
        conn.close()
    return results



def delete_contact(contact_id):
    """
    Delete a contact by ID.
    """
    conn = get_connection()
    if conn:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM contacts WHERE id = %s", (contact_id,))
        conn.commit()
        conn.close()
        return True
    return False



def list_contacts():
    """
    Return all contacts from MySQL database.
    """
    conn = get_connection()
    contacts = []
    if conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM contacts")
        contacts = cursor.fetchall()
        conn.close()
    return contacts
