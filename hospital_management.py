import streamlit as st
import sqlite3
import pandas as pd

# Database Connection
conn = sqlite3.connect('hospital_data.db', check_same_thread=False)
c = conn.cursor()

# Tables Banayein (E-R Diagram implementation)
c.execute('CREATE TABLE IF NOT EXISTS Doctors (DID TEXT PRIMARY KEY, Name TEXT, Specialization TEXT, Salary INTEGER)')
c.execute('CREATE TABLE IF NOT EXISTS Patients (PID TEXT PRIMARY KEY, Name TEXT, Sex TEXT, Date_Admitted TEXT)')
c.execute('CREATE TABLE IF NOT EXISTS Medicines (Code TEXT PRIMARY KEY, Name TEXT, Price INTEGER, Quantity INTEGER)')
conn.commit()

st.set_page_config(page_title="Mughal Systems: Hospital Pro", layout="wide")
st.title("🏥 Mughal Systems: Hospital Management")

menu = ["Doctors Entry", "Patient Admission", "Medicine Store", "View & Search Records"]
choice = st.sidebar.selectbox("Menu", menu)

if choice == "Doctors Entry":
    st.subheader("👨‍⚕️ Naya Doctor Add Karein")
    col1, col2 = st.columns(2)
    with col1:
        did = st.text_input("Doctor ID (DID)")
        dname = st.text_input("Doctor Name")
    with col2:
        spec = st.text_input("Specialization")
        sal = st.number_input("Salary", step=1000)
    
    if st.button("Doctor Save Karein"):
        c.execute('INSERT INTO Doctors VALUES (?,?,?,?)', (did, dname, spec, sal))
        conn.commit()
        st.success(f"Doctor {dname} ka record save ho gaya!")

elif choice == "Patient Admission":
    st.subheader("🤒 Naya Patient Admit Karein")
    pid = st.text_input("Patient ID (PID)")
    pname = st.text_input("Patient Name")
    psex = st.radio("Sex", ["Male", "Female", "Other"])
    pdate = st.date_input("Date of Admission")
    
    if st.button("Patient Save Karein"):
        c.execute('INSERT INTO Patients VALUES (?,?,?,?)', (pid, pname, psex, str(pdate)))
        conn.commit()
        st.success(f"Patient {pname} admit ho gaya!")

elif choice == "Medicine Store":
    st.subheader("💊 Medicine Inventory Management")
    m_code = st.text_input("Medicine Code")
    m_name = st.text_input("Medicine Name")
    m_price = st.number_input("Price per unit", step=10)
    m_qty = st.number_input("Stock Quantity", step=1)
    
    if st.button("Stock Update Karein"):
        c.execute('INSERT INTO Medicines VALUES (?,?,?,?)', (m_code, m_name, m_price, m_qty))
        conn.commit()
        st.success(f"{m_name} ka stock update ho gaya!")

else:
    st.subheader("📋 Hospital Records & Search")
    tab1, tab2, tab3 = st.tabs(["Doctors", "Patients", "Medicines"])
    
    with tab1:
        df_doc = pd.read_sql_query("SELECT * FROM Doctors", conn)
        st.dataframe(df_doc, use_container_width=True)
        
    with tab2:
        search_pid = st.text_input("🔍 Search Patient by ID (PID)")
        if search_pid:
            df_search = pd.read_sql_query(f"SELECT * FROM Patients WHERE PID='{search_pid}'", conn)
            st.write(df_search)
        else:
            df_pat = pd.read_sql_query("SELECT * FROM Patients", conn)
            st.dataframe(df_pat, use_container_width=True)

    with tab3:
        df_med = pd.read_sql_query("SELECT * FROM Medicines", conn)
        st.dataframe(df_med, use_container_width=True)