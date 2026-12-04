import streamlit as st
import uuid
from database import initialize_database, save_booking, get_booking, cancel_booking, get_all_bookings

# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="Healthcare App",
    page_icon="Healthcare"
)
initialize_database()

# ==================================================
# SAMPLE HOSPITAL DATA
# ==================================================

hospitals = [

    {
        "name": "City Care Hospital",
        "location": "Delhi",
        "address": "Main Road, Delhi",
        "distance": 2.5,
        "phone": "011-12345678",
        "rating": 4.5,
        "price": 500,
        "emergency": True,
        "opening_hours": "24 hours",

        "consultation_types": [
            "In-person",
            "Online",
            "Home Visit"
        ],
        "doctors": [
        {
            "name": "Dr. A. Sharma",
            "specialty": "General Care"
        },
        {
            "name": "Dr. R. Mehta",
            "specialty": "Heart"
        }
        ],

        "facilities": [
            "Emergency Department",
            "Pharmacy",
            "Diagnostic Lab",
            "Parking"
        ],

        "services": [
            "General Care",
            "Heart",
            "Diagnostics"
        ]
    },

    {
        "name": "Metro Health Centre",
        "location": "Gurugram",
        "address": "Sector 18, Gurugram",
        "distance": 5.2,
        "phone": "0124-23456789",
        "rating": 4.2,
        "price": 350,
        "emergency": False,
        "opening_hours": "8:00 AM - 8:00 PM",

        "consultation_types": [
            "In-person",
            "Online"
        ],
        "doctors": [
            {
                "name": "Dr. P. Verma",
                "specialty": "General Care"
            },
            {
                "name": "Dr. N. Kapoor",
                "specialty": "Bones & Joints"
            }
        ],

        "facilities": [
            "ICU",
            "Pharmacy",
            "Parking"
        ],

        "services": [
            "General Care",
            "Bones & Joints",
            "Diagnostics"
        ]
    },

    {
        "name": "LifeLine Hospital",
        "location": "Noida",
        "address": "Sector 18, Noida",
        "distance": 7.1,
        "phone": "0120-34567890",
        "rating": 4.7,
        "price": 700,
        "emergency": True,
        "opening_hours": "24 hours",

        "consultation_types": [
            "In-person",
            "Online",
            "Home Visit"
        ],
        "doctors": [
            {
                "name": "Dr. S. Rao",
                "specialty": "Heart"
            },
            {
                "name": "Dr. K. Singh",
                "specialty": "Neurology"
            },
            {
                "name": "Dr. M. Jain",
                "specialty": "Eye"
            }
        ],

        "facilities": [
            "Emergency Department",
            "Pharmacy",
            "Diagnostic Lab",
            "Parking"
        ],

        "services": [
            "Heart",
            "Eye",
            "Neurology",
            "Emergency"
        ]
    },

    {
        "name": "Community Health Hospital",
        "location": "Faridabad",
        "address": "Central Road, Faridabad",
        "distance": 4.0,
        "phone": "0129-45678901",
        "rating": 4.0,
        "price": 300,
        "emergency": False,
        "opening_hours": "9:00 AM - 6:00 PM",

        "consultation_types": [
            "In-person",
            "Online"
        ],
        "doctors": [
            {
                "name": "Dr. R. Gupta",
                "specialty": "General Care"
            },
            {
                "name": "Dr. P. Malhotra",
                "specialty": "Dental"
            }
        ],

        "facilities": [
            "Emergency Department",
            "Diagnostic Lab",
            "Ambulance"
        ],

        "services": [
            "General Care",
            "Dental",
            "Eye",
            "Diagnostics"
        ]
    }
]
doctors = [
    {
        "name": "Dr. A. Sharma",
        "specialty": "General Physician",
        "hospital": "City Care Hospital",
        "location": "Delhi",
        "consultation_fee": 500,
        "consultation_types": ["In-person", "Online"]
    },
    {
        "name": "Dr. R. Mehta",
        "specialty": "Cardiologist",
        "hospital": "City Care Hospital",
        "location": "Delhi",
        "consultation_fee": 800,
        "consultation_types": ["In-person", "Online"]
    },
    {
        "name": "Dr. P. Verma",
        "specialty": "General Physician",
        "hospital": "Metro Health Centre",
        "location": "Gurugram",
        "consultation_fee": 350,
        "consultation_types": ["In-person", "Online"]
    },
    {
        "name": "Dr. N. Kapoor",
        "specialty": "Orthopedic Doctor",
        "hospital": "Metro Health Centre",
        "location": "Gurugram",
        "consultation_fee": 600,
        "consultation_types": ["In-person"]
    },
    {
        "name": "Dr. S. Rao",
        "specialty": "Cardiologist",
        "hospital": "LifeLine Hospital",
        "location": "Noida",
        "consultation_fee": 700,
        "consultation_types": ["In-person", "Online", "Home Visit"]
    },
    {
        "name": "Dr. K. Singh",
        "specialty": "Neurologist",
        "hospital": "LifeLine Hospital",
        "location": "Noida",
        "consultation_fee": 900,
        "consultation_types": ["In-person", "Online"]
    },
    {
        "name": "Dr. M. Jain",
        "specialty": "Eye Specialist",
        "hospital": "LifeLine Hospital",
        "location": "Noida",
        "consultation_fee": 550,
        "consultation_types": ["In-person", "Online"]
    },
    {
        "name": "Dr. R. Gupta",
        "specialty": "General Physician",
        "hospital": "Community Health Hospital",
        "location": "Faridabad",
        "consultation_fee": 300,
        "consultation_types": ["In-person", "Online"]
    },
    {
        "name": "Dr. P. Malhotra",
        "specialty": "Dentist",
        "hospital": "Community Health Hospital",
        "location": "Faridabad",
        "consultation_fee": 400,
        "consultation_types": ["In-person"]
    },
    {
        "name": "Dr. T. Khanna",
        "specialty": "ENT Specialist",
        "hospital": "Community Health Hospital",
        "location": "Faridabad",
        "consultation_fee": 450,
        "consultation_types": ["In-person", "Online"]
    }
]

diagnostic_centres = [
    {
        "name": "City Diagnostics",
        "location": "Delhi",
        "distance": 2.1,
        "tests": {
            "Blood Tests": 350,
            "Urine Tests": 150,
            "X-Ray": 500,
            "Heart Tests": 800,
            "Diabetes Tests": 200
        }
    },
    {
        "name": "Metro Pathology Lab",
        "location": "Gurugram",
        "distance": 3.4,
        "tests": {
            "Blood Tests": 300,
            "Urine Tests": 120,
            "Thyroid Tests": 400,
            "Diabetes Tests": 180
        }
    },
    {
        "name": "LifeScan Diagnostics",
        "location": "Noida",
        "distance": 5.0,
        "tests": {
            "X-Ray": 550,
            "CT Scan": 2500,
            "MRI Scan": 5000,
            "Heart Tests": 900
        }
    },
    {
        "name": "Community Diagnostic Centre",
        "location": "Faridabad",
        "distance": 4.2,
        "tests": {
            "Blood Tests": 280,
            "Urine Tests": 100,
            "X-Ray": 450,
            "Diabetes Tests": 170,
            "Thyroid Tests": 380
        }
    }
]


# ==================================================
# SESSION STATE
# ==================================================

if "page" not in st.session_state:
    st.session_state.page = "home"

if "selected_category" not in st.session_state:
    st.session_state.selected_category = None

if "selected_hospital" not in st.session_state:
    st.session_state.selected_hospital = None

if "comparison_hospitals" not in st.session_state:
    st.session_state.comparison_hospitals = []

if "confirmed_appointment" not in st.session_state:
    st.session_state.confirmed_appointment = None

if "selected_doctor_category" not in st.session_state:
    st.session_state.selected_doctor_category = None

if "selected_doctor" not in st.session_state:
    st.session_state.selected_doctor = None

if "doctor_booking_type" not in st.session_state:
    st.session_state.doctor_booking_type = None

if "selected_diagnostic_category" not in st.session_state:
    st.session_state.selected_diagnostic_category = None

if "selected_diagnostic_centre" not in st.session_state:
    st.session_state.selected_diagnostic_centre = None

if "confirmed_diagnostic_booking" not in st.session_state:
    st.session_state.confirmed_diagnostic_booking = None


# ==================================================
# HOME PAGE
# ==================================================

if st.session_state.page == "home":

    st.title("Healthcare App")

    st.write("What do you need help with?")

    st.divider()

    if st.button(
        "Find a Hospital",
        use_container_width=True
    ):
        st.session_state.page = "hospital"

    if st.button("Find a Doctor", use_container_width=True):
        st.session_state.page = "doctor"

    if st.button("Diagnostic Tests", use_container_width=True):
        st.session_state.page = "diagnostics"
        st.write("Diagnostic services coming soon.")

    if st.button("My Bookings", use_container_width=True):
        st.session_state.page = "my_bookings"

    if st.button(
        "Emergency Help",
        use_container_width=True
    ):
        st.session_state.page = "emergency"

# ==================================================
# MY BOOKINGS PAGE
# ==================================================

elif st.session_state.page == "my_bookings":

    st.title("My Bookings")

    st.write("Enter your booking reference and phone number to retrieve a saved booking.")

    st.divider()

    booking_reference = st.text_input(
        "Booking Reference",
        placeholder="e.g., DR-9EACB448",
        key="my_booking_reference"
    ).strip().upper()

    patient_phone = st.text_input(
        "Phone Number",
        max_chars=10,
        key="my_booking_phone"
    )

    if st.button("Find Booking", use_container_width=True):

        if not booking_reference:
            st.error("Please enter your booking reference.")

        elif not patient_phone.isdigit() or len(patient_phone) != 10:
            st.error("Enter a valid 10-digit phone number.")

        else:
            booking_reference = booking_reference.strip().upper()
            patient_phone = patient_phone.strip()

            booking = get_booking(booking_reference)

            if booking is None or str(booking["phone"]).strip() != patient_phone:
                st.error("No matching booking found. Check your reference and phone number.")

            else:
                st.success("Booking record found.")
                st.write(f"Booking Status: {booking['status']}")

                st.write(f"Booking Reference: {booking['booking_id']}")
                st.write(f"Booking Type: {booking['booking_type']}")
                st.write(f"Test or Specialty: {booking['item_name']}")
                st.write(f"Provider: {booking['provider_name']}")
                st.write(f"Location: {booking['location']}")

                if booking["amount"] is not None:
                    st.write(f"Sample Fee: ₹{booking['amount']}")

                st.write(f"Date: {booking['booking_date']}")
                st.write(f"Time: {booking['booking_time']}")
                st.write(f"Patient: {booking['patient_name']}")

                if booking["email"]:
                    st.write(f"Email: {booking['email']}")
                if booking["status"] == "Confirmed":

                    if st.button("Cancel Booking", key="cancel_saved_booking"):
                        if cancel_booking(booking["booking_id"]):
                            st.success("Booking cancelled successfully.")
                            st.rerun()
                        else:
                            st.error("Unable to cancel this booking.")

    st.divider()
    st.subheader("Booking History")

    history_phone = st.text_input(
        "Enter your phone number to view all bookings",
        max_chars=10,
        key="history_phone"
    )

    if st.button("View Booking History", use_container_width=True):
        if len(history_phone) != 10 or not history_phone.isdigit():
            st.error("Please enter a valid 10-digit phone number.")
        else:
            all_bookings = get_all_bookings(history_phone)

            if not all_bookings:
                st.info("No booking history found.")
            else:
                for booking in all_bookings:
                    with st.expander(
                        f"{booking['booking_id']} - {booking['status']}"
                    ):
                        st.write(f"Booking Type: {booking['booking_type']}")
                        st.write(f"Patient Name: {booking['patient_name']}")
                        st.write(f"Phone: {booking['phone']}")
                        st.write(f"Status: {booking['status']}")

    if st.button("Back to Home", use_container_width=True):
        st.session_state.page = "home"


# ==================================================
# HOSPITAL CATEGORY PAGE
# ==================================================

elif st.session_state.page == "hospital":

    st.title("Find a Hospital")

    st.write(
        "What type of healthcare service do you need?"
    )

    st.divider()

    categories = [
        "General Care",
        "Heart",
        "Bones & Joints",
        "Eye",
        "Ear, Nose & Throat",
        "Dental",
        "Neurology",
        "Diagnostics",
        "Emergency"
    ]

    for category in categories:

        if st.button(
            category,
            use_container_width=True
        ):

            st.session_state.selected_category = category
            st.session_state.page = "results"

    st.divider()

    if st.button(
        "Back",
        use_container_width=True
    ):
        st.session_state.page = "home"

# ==================================================
# DOCTOR CATEGORY PAGE
# ==================================================

elif st.session_state.page == "doctor":

    st.title("Find a Doctor")

    st.write("What type of doctor do you need?")

    st.divider()

    doctor_categories = [
        "General Physician",
        "Cardiologist",
        "Orthopedic Doctor",
        "Eye Specialist",
        "ENT Specialist",
        "Dentist",
        "Neurologist"
    ]

    for category in doctor_categories:

        if st.button(category, use_container_width=True):

            st.session_state.selected_doctor_category = category
            st.session_state.page = "doctor_results"

    st.divider()

    if st.button("Back", use_container_width=True):
        st.session_state.page = "home"

# ==================================================
# DOCTOR RESULTS PAGE
# ==================================================

elif st.session_state.page == "doctor_results":

    selected_doctor_category = st.session_state.selected_doctor_category

    st.title("Doctors")
    locations = [
        "All Locations",
        "Delhi",
        "Gurugram",
        "Noida",
        "Faridabad"
    ]

    selected_doctor_location = st.selectbox(
        "Where are you looking?",
        locations
    )
    doctor_search_query = st.text_input(
        "Search Doctor",
        placeholder="Enter doctor name",
        key="doctor_search_query"
    )

    st.write(
        f"Showing doctors for: **{selected_doctor_category}**"
    )

    st.divider()

    found_doctors = []

    for doctor in doctors:
        location_match = (
            selected_doctor_location.strip().lower() == "all locations"
            or doctor["location"].strip().lower() == selected_doctor_location.strip().lower()
        )

        specialty_match = (
            doctor["specialty"].strip().lower()
            == selected_doctor_category.strip().lower()
        )

        doctor_name_match = (
            doctor_search_query.strip().lower()
            in doctor["name"].lower()
        )
        if specialty_match and location_match and doctor_name_match:
            found_doctors.append(doctor)

    doctor_sort_option = st.selectbox(
        "Sort doctors by",
        [
            "Lowest Consultation Fee",
            "Highest Consultation Fee",
            "Doctor Name"
        ],
        key="doctor_sort_option"
    )

    if doctor_sort_option == "Lowest Consultation Fee":
        found_doctors.sort(
            key=lambda doctor: doctor["consultation_fee"]
        )

    elif doctor_sort_option == "Highest Consultation Fee":
        found_doctors.sort(
            key=lambda doctor: doctor["consultation_fee"],
            reverse=True
        )

    elif doctor_sort_option == "Doctor Name":
        found_doctors.sort(
            key=lambda doctor: doctor["name"]
        )
        
    if len(found_doctors) == 0:

        st.warning(
            "No doctors found for this specialty."
        )

    else:

        for doctor in found_doctors:

            st.subheader(doctor["name"])

            st.write(
                f"Specialty: {doctor['specialty']}"
            )

            st.write(
                f"Hospital: {doctor['hospital']}"
            )

            st.write(
                f"Location: {doctor['location']}"
            )

            st.write(
                f"Consultation Fee: ₹{doctor['consultation_fee']}"
            )

            st.write(
                "Consultation Options: "
                + ", ".join(doctor["consultation_types"])
            )

            if st.button(
                "View Doctor",
                key=f"view_doctor_{doctor['name']}",
                use_container_width=True
            ):
                st.session_state.selected_doctor = doctor
                st.session_state.page = "doctor_details"

            st.divider()

    if st.button(
        "Back to Doctor Categories",
        use_container_width=True
    ):
        st.session_state.page = "doctor"

# ==================================================
# DOCTOR DETAILS PAGE
# ==================================================

elif st.session_state.page == "doctor_details":

    doctor = st.session_state.selected_doctor

    st.title("Doctor Details")

    st.subheader(doctor["name"])

    st.write(
        f"Specialty: {doctor['specialty']}"
    )

    st.write(
        f"Hospital: {doctor['hospital']}"
    )

    st.write(
        f"Location: {doctor['location']}"
    )

    st.write(
        f"Consultation Fee: ₹{doctor['consultation_fee']}"
    )

    st.divider()

    st.subheader("Consultation Options")

    consultation_types = doctor["consultation_types"]

    if "In-person" in consultation_types:
        if st.button(
            "Book In-person Appointment",
            use_container_width=True
        ):
           st.session_state.selected_doctor = doctor
           st.session_state.doctor_booking_type = "In-person"
           st.session_state.page = "doctor_booking"

    if "Online" in consultation_types:
        if st.button(
            "Online Consultation",
            use_container_width=True
        ):
            st.session_state.selected_doctor = doctor
            st.session_state.doctor_booking_type = "Online"
            st.session_state.page = "doctor_booking"


    st.divider()

    if st.button(
        "Back to Doctor Results",
        use_container_width=True
    ):
        st.session_state.page = "doctor_results"

# ==================================================
# DOCTOR BOOKING PAGE
# ==================================================

elif st.session_state.page == "doctor_booking":

    doctor = st.session_state.selected_doctor

    st.title("Book Appointment")

    st.write(f"Doctor: {doctor['name']}")
    st.write(f"Specialty: {doctor['specialty']}")
    st.write(f"Hospital: {doctor['hospital']}")
    st.write(f"Location: {doctor['location']}")
    st.write(f"Consultation Fee: ₹{doctor['consultation_fee']}")

    st.divider()

    st.subheader("Select Date")

    selected_date = st.date_input(
        "Appointment Date",
        key="doctor_booking_date"
    )

    st.subheader("Select Time")

    available_times = [
        "10:00 AM",
        "11:00 AM",
        "12:00 PM",
        "2:00 PM",
        "3:00 PM",
        "4:00 PM"
    ]

    selected_time = st.selectbox(
        "Available Time",
        available_times,
        key="doctor_booking_time"
    )

    st.divider()

    st.subheader("Patient Details")

    patient_name = st.text_input(
        "Patient Name",
        key="doctor_booking_name"
    )

    patient_phone = st.text_input(
        "Phone Number",
        max_chars=10,
        key="doctor_booking_phone"
    )

    patient_email = st.text_input(
        "Email (Optional)",
        key="doctor_booking_email"
    )

    st.divider()

    if st.button(
        "Confirm Appointment",
        use_container_width=True
    ):

        if not patient_name.strip():
            st.error("Please enter patient name.")

        elif not patient_phone.isdigit():
            st.error("Phone number must contain digits only.")

        elif len(patient_phone) != 10:
            st.error("Phone number must be exactly 10 digits.")

        else:

            import uuid

            st.session_state.confirmed_appointment = {
                "booking_id": "DR-" + uuid.uuid4().hex[:8].upper(),
                "type": st.session_state.doctor_booking_type,
                "hospital": doctor["hospital"],
                "doctor": doctor["name"],
                "specialty": doctor["specialty"],
                "date": str(selected_date),
                "time": selected_time,
                "patient_name": patient_name,
                "phone": patient_phone,
                "email": patient_email
            }
            save_booking({
                "booking_id": st.session_state.confirmed_appointment["booking_id"],
                "booking_type": st.session_state.doctor_booking_type,
                "item_name": doctor["specialty"],
                "provider_name": doctor["name"],
                "location": doctor["location"],
                "amount": doctor["consultation_fee"],
                "booking_date": str(selected_date),
                "booking_time": selected_time,
                "patient_name": patient_name.strip(),
                "phone": patient_phone,
                "email": patient_email.strip()
            })

            st.session_state.page = "appointment_confirmation"

    if st.button(
        "Back to Doctor",
        use_container_width=True
    ):
        st.session_state.page = "doctor_details"

# ==================================================
# DIAGNOSTICS CATEGORY PAGE
# ==================================================

elif st.session_state.page == "diagnostics":

    st.title("Diagnostic Tests")

    st.write("What type of test do you need?")

    st.divider()

    diagnostic_categories = [
        "Blood Tests",
        "Urine Tests",
        "X-Ray",
        "CT Scan",
        "MRI Scan",
        "Heart Tests",
        "Diabetes Tests",
        "Thyroid Tests"
    ]

    selected_diagnostic_category = st.selectbox(
        "Select Test Category",
        diagnostic_categories,
        key="diagnostic_category_select"
    )

    if st.button("Continue", use_container_width=True):
        st.session_state.selected_diagnostic_category = (
            selected_diagnostic_category
        )
        st.session_state.page = "diagnostic_results"

    st.divider()

    if st.button("Back to Home", use_container_width=True):
        st.session_state.page = "home"

# ==================================================
# DIAGNOSTIC RESULTS PAGE
# ==================================================

elif st.session_state.page == "diagnostic_results":

    selected_test = st.session_state.selected_diagnostic_category

    st.title("Diagnostic Centres")

    st.write(f"Showing providers for: {selected_test}")

    st.caption("Provider names, distances, and prices are sample data.")

    st.divider()
    selected_diagnostic_location = st.selectbox(
        "Filter by Location",
        [
            "All Locations",
            "Delhi",
            "Gurugram",
            "Noida",
            "Faridabad"
        ],
        key="diagnostic_location_filter"
    )
    found_centres = []

    for centre in diagnostic_centres:
        test_match = selected_test in centre["tests"]

        location_match = (
            selected_diagnostic_location == "All Locations"
            or centre["location"] == selected_diagnostic_location
        )

        if test_match and location_match:
            found_centres.append(centre)

    if len(found_centres) == 0:

        st.warning("No diagnostic centres found for this test.")

    else:

        sort_option = st.selectbox(
            "Sort centres by",
            [
                "Lowest Price",
                "Nearest First"
            ],
            key="diagnostic_sort_option"
        )

        if sort_option == "Lowest Price":
            found_centres.sort(
                key=lambda centre: centre["tests"][selected_test]
            )

        else:
            found_centres.sort(
                key=lambda centre: centre["distance"]
            )

        for centre in found_centres:

            st.subheader(centre["name"])

            st.write(f"Location: {centre['location']}")

            st.write(f"Distance: {centre['distance']} km")

            st.write(
                f"Sample price for {selected_test}: "
                f"₹{centre['tests'][selected_test]}"
            )
            if st.button(
                "Book This Test",
                key=f"book_test_{centre['name']}",
                use_container_width=True
            ):
                st.session_state.confirmed_diagnostic_booking = None
                st.session_state.selected_diagnostic_centre = centre
                st.session_state.page = "diagnostic_booking"

            st.divider()

    if st.button("Back to Test Categories", use_container_width=True):
        st.session_state.page = "diagnostics"
# ==================================================
# DIAGNOSTIC BOOKING PAGE
# ==================================================

elif st.session_state.page == "diagnostic_booking":

    centre = st.session_state.selected_diagnostic_centre
    selected_test = st.session_state.selected_diagnostic_category

    st.title("Book Diagnostic Test")

    st.write(f"Test: {selected_test}")
    st.write(f"Diagnostic Centre: {centre['name']}")
    st.write(f"Location: {centre['location']}")
    st.write(f"Sample Price: ₹{centre['tests'][selected_test]}")

    st.divider()

    selected_date = st.date_input(
        "Test Date",
        key="diagnostic_booking_date"
    )

    available_times = [
        "9:00 AM",
        "10:00 AM",
        "11:00 AM",
        "12:00 PM",
        "2:00 PM",
        "3:00 PM",
        "4:00 PM"
    ]

    selected_time = st.selectbox(
        "Available Time",
        available_times,
        key="diagnostic_booking_time"
    )

    st.divider()

    st.subheader("Patient Details")

    patient_name = st.text_input(
        "Patient Name",
        key="diagnostic_patient_name"
    )

    patient_phone = st.text_input(
        "Phone Number",
        max_chars=10,
        key="diagnostic_patient_phone"
    )

    patient_email = st.text_input(
        "Email (Optional)",
        key="diagnostic_patient_email"
    )

    st.divider()

    if st.button("Confirm Test Booking", use_container_width=True):

        if not patient_name.strip():
            st.error("Please enter the patient name.")

        elif not patient_phone.isdigit():
            st.error("Phone number must contain digits only.")

        elif len(patient_phone) != 10:
            st.error("Phone number must contain exactly 10 digits.")

        else:
            st.session_state.confirmed_diagnostic_booking = {
                "booking_id": "DT-" + uuid.uuid4().hex[:8].upper(),
                "test": selected_test,
                "centre": centre["name"],
                "location": centre["location"],
                "price": centre["tests"][selected_test],
                "date": str(selected_date),
                "time": selected_time,
                "patient_name": patient_name.strip(),
                "phone": patient_phone,
                "email": patient_email.strip()
            }
            save_booking({
                "booking_id": st.session_state.confirmed_diagnostic_booking["booking_id"],
                "booking_type": "Diagnostic Test",
                "item_name": selected_test,
                "provider_name": centre["name"],
                "location": centre["location"],
                "amount": centre["tests"][selected_test],
                "booking_date": str(selected_date),
                "booking_time": selected_time,
                "patient_name": patient_name.strip(),
                "phone": patient_phone,
                "email": patient_email.strip()
            })

            st.session_state.page = "diagnostic_booking_confirmation"

    if st.button("Back to Diagnostic Results", use_container_width=True):
        st.session_state.page = "diagnostic_results"


# ==================================================
# DIAGNOSTIC BOOKING CONFIRMATION
# ==================================================

elif st.session_state.page == "diagnostic_booking_confirmation":

    booking = st.session_state.confirmed_diagnostic_booking

    st.title("Diagnostic Booking Confirmation")

    if booking is None:

        st.warning("No diagnostic booking was found.")

        if st.button("Back to Diagnostic Tests", use_container_width=True):
            st.session_state.page = "diagnostics"

    else:

        st.success("Your sample booking has been created.")

        st.write(f"Booking Reference: {booking['booking_id']}")
        st.write(f"Test: {booking['test']}")
        st.write(f"Diagnostic Centre: {booking['centre']}")
        st.write(f"Location: {booking['location']}")
        st.write(f"Sample Price: ₹{booking['price']}")
        st.write(f"Date: {booking['date']}")
        st.write(f"Time: {booking['time']}")

        st.divider()

        st.subheader("Patient Details")

        st.write(f"Name: {booking['patient_name']}")
        st.write(f"Phone: {booking['phone']}")

        if booking["email"]:
            st.write(f"Email: {booking['email']}")

        st.caption(
            "This is a prototype booking. No real diagnostic centre "
            "has been contacted and no appointment is confirmed with a provider."
        )

        if st.button("Back to Diagnostic Results", use_container_width=True):
            st.session_state.page = "diagnostic_results"

        if st.button("Back to Home", use_container_width=True):
            st.session_state.page = "home"
# ==================================================
# EMERGENCY HELP PAGE
# ==================================================

elif st.session_state.page == "emergency":

    st.title("Emergency Help")

    st.warning(
        "This is a prototype. Hospital listings are sample data "
        "and are not verified for real emergencies."
    )

    st.write("Find hospitals marked as offering emergency care.")

    st.subheader("Emergency Helpline")

    st.write(
        "For urgent emergency assistance in India, dial 112."
    )

    st.markdown("[Call 112](tel:112)")

    st.caption(
        "On supported phones, this link may open the phone dialer. "
        "If it does not, dial 112 manually."
    )

    st.divider()
    emergency_location = st.selectbox(
        "Select Location",
        [
            "All Locations",
            "Delhi",
            "Gurugram",
            "Noida",
            "Faridabad"
        ],
        key="emergency_location"
    )

    emergency_hospitals = []

    for hospital in hospitals:

        location_match = (
            emergency_location == "All Locations"
            or hospital["location"] == emergency_location
        )

        if hospital["emergency"] and location_match:
            emergency_hospitals.append(hospital)

    if not emergency_hospitals:

        st.info("No matching sample hospitals found.")

    else:

        emergency_hospitals.sort(
            key=lambda hospital: hospital["distance"]
        )

        for hospital in emergency_hospitals:

            st.subheader(hospital["name"])

            st.write(f"Location: {hospital['location']}")
            st.write(f"Address: {hospital['address']}")
            st.write(f"Distance: {hospital['distance']} km")
            st.write(f"Opening Hours: {hospital['opening_hours']}")

            if st.button(
                "View Hospital Details",
                key=f"emergency_view_{hospital['name']}",
                use_container_width=True
            ):
                st.session_state.hospital_details_return_page = "emergency"
                st.session_state.selected_hospital = hospital
                st.session_state.page = "hospital_details"

            st.divider()

    if st.button("Back to Home", use_container_width=True):
        st.session_state.page = "home"

# ==================================================
# HOSPITAL RESULTS PAGE
# ==================================================

elif st.session_state.page == "results":

    selected_category = st.session_state.selected_category

    st.title("Hospitals Near You")

    st.write(
        f"Showing hospitals for: **{selected_category}**"
    )

    st.divider()


    # ----------------------------------------------
    # LOCATION SELECTION
    # ----------------------------------------------

    locations = [
        "All Locations",
        "Delhi",
        "Gurugram",
        "Noida",
        "Faridabad"
    ]

    selected_location = st.selectbox(
        "Where are you looking?",
        locations
    )
    search_query = st.text_input(
        "Search Hospital",
        placeholder="Enter hospital name"
    )

    # ----------------------------------------------
    # SORTING
    # ----------------------------------------------

    sort_option = st.selectbox(
        "How would you like to sort hospitals?",
        [
            "Nearest First",
            "Highest Rated",
            "Lowest Price"
        ]
    )

    # ----------------------------------------------
    # FIND MATCHING HOSPITALS
    # ----------------------------------------------

    found_hospitals = []

    for hospital in hospitals:

        category_match = (
            selected_category in hospital["services"]
        )

        location_match = (
            selected_location == "All Locations"
            or hospital["location"] == selected_location
        )

        search_match = (
            search_query.strip() == ""
            or search_query.lower() in hospital["name"].lower()
        )

        if category_match and location_match and search_match:

            found_hospitals.append(hospital)

    # ----------------------------------------------
    # SORT HOSPITALS
    # ----------------------------------------------

    if sort_option == "Nearest First":

        found_hospitals.sort(
            key=lambda hospital: hospital["distance"]
        )

    elif sort_option == "Highest Rated":

        found_hospitals.sort(
            key=lambda hospital: hospital["rating"],
            reverse=True
        )

    elif sort_option == "Lowest Price":

        found_hospitals.sort(
            key=lambda hospital: hospital["price"]
        )

    # ----------------------------------------------
    # DISPLAY RESULTS
    # ----------------------------------------------

    if len(found_hospitals) == 0:

        st.warning(
            "No hospitals found for this service and location."
        )

    else:

        for hospital in found_hospitals:

            st.subheader(
                hospital["name"]
            )

            st.write(
                f"Location: {hospital['location']}"
            )

            st.write(
                f"Distance: {hospital['distance']} km"
            )

            st.write(
                f"Consultation price: ₹{hospital['price']}"
            )

            if hospital["emergency"]:
                st.write("Emergency Care: Available")
            else:
                st.write("Emergency Care: Not Available")

            st.write(
                "Services: "
                + ", ".join(hospital["services"])
            )

            # --------------------------------------
            # COMPARISON CHECKBOX
            # --------------------------------------

            compare_selected = st.checkbox(
                "Select for comparison",
                key=f"compare_{hospital['name']}"
            )

            if compare_selected:

                if hospital not in st.session_state.comparison_hospitals:

                    st.session_state.comparison_hospitals.append(
                        hospital
                    )

            else:

                if hospital in st.session_state.comparison_hospitals:

                    st.session_state.comparison_hospitals.remove(
                        hospital
                    )

            # --------------------------------------
            # VIEW HOSPITAL
            # --------------------------------------

            if st.button(
                "View Hospital",
                key=f"view_{hospital['name']}",
                use_container_width=True
            ):

                st.session_state.hospital_details_return_page = "results"
                st.session_state.selected_hospital = hospital
                st.session_state.page = "hospital_details"

            st.divider()

    # ----------------------------------------------
    # COMPARE SELECTED HOSPITALS
    # ----------------------------------------------

    if len(st.session_state.comparison_hospitals) >= 2:

        if st.button(
            "Compare Selected Hospitals",
            use_container_width=True
        ):

            st.session_state.page = "comparison"

    elif len(st.session_state.comparison_hospitals) == 1:

        st.info(
            "Select at least one more hospital to compare."
        )

    # ----------------------------------------------
    # BACK
    # ----------------------------------------------

    if st.button(
        "Back to Categories",
        use_container_width=True
    ):

        st.session_state.page = "hospital"



# ==================================================
# HOSPITAL DETAILS PAGE
# ==================================================

elif st.session_state.page == "hospital_details":

    hospital = st.session_state.selected_hospital

    st.title(
        hospital["name"]
    )

    st.write(
        f"Distance: {hospital['distance']} km"
    )

    st.write(
        f"Consultation price: ₹{hospital['price']}"
    )

    st.write(
        f"Location: {hospital['location']}"
    )

    st.write(
        f"Address: {hospital['address']}"
    )

    if hospital["emergency"]:

        st.write(
            "Emergency Care: Available"
        )

    else:

        st.write(
            "Emergency Care: Not Available"
        )

    st.write(
        f"Opening Hours: {hospital['opening_hours']}"
    )

    st.write(
        f"Phone: {hospital['phone']}"
    )
    if st.button(
        "Call Hospital",
        use_container_width=True
    ):
        st.write(
            f"Call: {hospital['phone']}"
        )

    st.divider()

    # ----------------------------------------------
    # AVAILABLE SERVICES
    # ----------------------------------------------

    st.subheader("Available Services")

    for service in hospital["services"]:

        st.write(
            f"• {service}"
        )

    st.divider()

    # ----------------------------------------------
    # FACILITIES
    # ----------------------------------------------

    st.subheader("Facilities")

    for facility in hospital["facilities"]:

        st.write(
            f"• {facility}"
        )

    st.divider()

    # ----------------------------------------------
    # CONSULTATION OPTIONS
    # ----------------------------------------------

    st.subheader("Consultation Options")

    consultation_types = hospital["consultation_types"]

    if "In-person" in consultation_types:

        if st.button(
            "Book In-person Appointment",
            use_container_width=True
        ):
            st.session_state.hospital_consultation_type = "In-person"
            st.session_state.page = "booking"

    if "Online" in consultation_types:

        if st.button(
            "Online Consultation",
            use_container_width=True
        ):
            st.session_state.hospital_consultation_type = "Online"
            st.session_state.page = "booking"

    if "Home Visit" in consultation_types:

        if st.button(
            "Home Visit",
            use_container_width=True
        ):
            st.session_state.page = "home_visit"

    st.divider()

    if st.button(
        "Back to Results",
        use_container_width=True
    ):
        st.session_state.page = st.session_state.get(
            "hospital_details_return_page",
            "results"
        )


# ==================================================
# HOSPITAL COMPARISON PAGE
# ==================================================

elif st.session_state.page == "comparison":

    st.title("Compare Hospitals")

    selected_hospitals = (
        st.session_state.comparison_hospitals
    )

    if len(selected_hospitals) < 2:

        st.warning(
            "Please select at least two hospitals."
        )

    else:

        st.subheader("Comparison")

        comparison_columns = st.columns(
            len(selected_hospitals) + 1
        )

        # ------------------------------------------
        # TABLE HEADER
        # ------------------------------------------

        with comparison_columns[0]:

            st.write(
                "Feature"
            )

        for index, hospital in enumerate(
            selected_hospitals
        ):

            with comparison_columns[index + 1]:

                st.write(
                    f"**{hospital['name']}**"
                )

        # ------------------------------------------
        # COMPARISON DATA
        # ------------------------------------------

        comparison_rows = {

            "Location": [
                hospital["location"]
                for hospital in selected_hospitals
            ],

            "Address": [
                hospital["address"]
                for hospital in selected_hospitals
            ],

            "Distance": [
                f"{hospital['distance']} km"
                for hospital in selected_hospitals
            ],

            "Consultation Price": [
                f"₹{hospital['price']}"
                for hospital in selected_hospitals
            ],

            "Emergency Care": [
                "Available"
                if hospital["emergency"]
                else "Not Available"
                for hospital in selected_hospitals
            ],

            "Opening Hours": [
                hospital["opening_hours"]
                for hospital in selected_hospitals
            ],

            "Services": [
                ", ".join(hospital["services"])
                for hospital in selected_hospitals
            ],

            "Facilities": [
                ", ".join(hospital["facilities"])
                for hospital in selected_hospitals
            ],

            "Consultation Types": [
                ", ".join(hospital["consultation_types"])
                for hospital in selected_hospitals
            ]
        }

        # ------------------------------------------
        # DISPLAY COMPARISON
        # ------------------------------------------

        for feature, values in comparison_rows.items():

            columns = st.columns(
                len(selected_hospitals) + 1
            )

            with columns[0]:

                st.write(
                    f"**{feature}**"
                )

            for index, value in enumerate(values):

                with columns[index + 1]:

                    st.write(value)

            st.divider()

    if st.button(
        "Back to Results",
        use_container_width=True
    ):

        st.session_state.page = "results"

# ==================================================
# APPOINTMENT BOOKING PAGE
# ==================================================

elif st.session_state.page == "booking":

    hospital = st.session_state.selected_hospital

    st.title("Book an Appointment")

    st.write(
        f"Hospital: {hospital['name']}"
    )

    st.write(
        f"Location: {hospital['location']}"
    )

    st.divider()

    st.subheader("Select Doctor")

    doctor_names = [
        doctor["name"]
        for doctor in hospital["doctors"]
    ]

    selected_doctor_name = st.selectbox(
        "Doctor",
        doctor_names
    )

    selected_doctor = next(
        doctor
        for doctor in hospital["doctors"]
        if doctor["name"] == selected_doctor_name
    )

    st.write(
        f"Specialty: {selected_doctor['specialty']}"
    )
    st.divider()

    st.subheader("Select Date")

    selected_date = st.date_input(
        "Appointment Date"
    )
    
    st.divider()

    st.subheader("Select Time")

    available_times = [
        "10:00 AM",
        "11:00 AM",
        "12:00 PM",
        "2:00 PM",
        "3:00 PM",
        "4:00 PM"
    ]

    selected_time = st.selectbox(
        "Available Time Slots",
        available_times
    )
    st.divider()

    st.subheader("Patient Details")

    patient_name = st.text_input(
        "Patient Name"
    )

    patient_phone = st.text_input(
        "Phone Number"
    )
    patient_email = st.text_input(
    "Email (Optional)"
    )   

    st.divider()

    if st.button(
    "Confirm Appointment",
    use_container_width=True
):
        if not patient_name.strip():

            st.error("Please enter the patient's name.")

        elif not patient_phone.strip():

            st.error("Please enter the phone number.")

        elif not patient_phone.isdigit():

            st.error("Please enter a valid phone number.")

        elif len(patient_phone) != 10:

            st.error("Phone number must contain 10 digits.")

        else:

            booking_id = "HC-" + uuid.uuid4().hex[:8].upper()
            consultation_type = st.session_state.get(
                "hospital_consultation_type",
                "In-person"
            )

            st.session_state.confirmed_appointment = {
                "booking_id": booking_id,
                "type": consultation_type,
                "hospital": hospital["name"],
                "doctor": selected_doctor_name,
                "specialty": selected_doctor["specialty"],
                "date": str(selected_date),
                "time": selected_time,
                "patient_name": patient_name,
                "phone": patient_phone,
                "email": patient_email
            }
            save_booking({
                "booking_id": st.session_state.confirmed_appointment["booking_id"],
                "booking_type": consultation_type,
                "item_name": selected_doctor["specialty"],
                "provider_name": selected_doctor["name"],
                "location": hospital["location"],
                "amount": hospital["price"],
                "booking_date": str(selected_date),
                "booking_time": selected_time,
                "patient_name": patient_name.strip(),
                "phone": patient_phone,
                "email": patient_email.strip()
            })
            st.session_state.page = "appointment_confirmation"

    if st.session_state.confirmed_appointment:
        appointment = st.session_state.confirmed_appointment

        st.success("Appointment confirmed successfully.")

        st.subheader("Appointment Details")

        st.write(f"Booking ID: {appointment['booking_id']}")
        st.write(f"Hospital: {appointment['hospital']}")
        st.write(f"Doctor: {appointment['doctor']}")
        st.write(f"Specialty: {appointment['specialty']}")
        st.write(f"Date: {appointment['date']}")
        st.write(f"Time: {appointment['time']}")
        st.write(f"Patient: {appointment['patient_name']}")
        st.write(f"Phone: {appointment['phone']}")

        if appointment["email"].strip():
            st.write(f"Email: {appointment['email']}")

    if st.button(
        "Back to Hospital",
        use_container_width=True
    ):

        st.session_state.page = "hospital_details"

# ==================================================
# APPOINTMENT CONFIRMATION PAGE
# ==================================================

elif st.session_state.page == "appointment_confirmation":

    appointment = st.session_state.confirmed_appointment

    st.title("Appointment Confirmed")

    st.write(
        f"Booking ID: {appointment['booking_id']}"
    )

    st.write(
        f"Hospital: {appointment['hospital']}"
    )
    st.write(
        f"Consultation Type: {appointment['type']}"
    )

    st.write(
        f"Doctor: {appointment['doctor']}"
    )

    st.write(
        f"Specialty: {appointment['specialty']}"
    )

    st.write(
        f"Date: {appointment['date']}"
    )

    st.write(
        f"Time: {appointment['time']}"
    )

    st.write(
        f"Patient: {appointment['patient_name']}"
    )

    st.write(
        f"Phone: {appointment['phone']}"
    )

    if appointment["email"].strip():

        st.write(
            f"Email: {appointment['email']}"
        )

    st.divider()
    if st.button(
        "View My Appointment",
        use_container_width=True
    ):
        st.session_state.page = "my_appointment"

    if st.button(
        "Back to Hospital",
        use_container_width=True
    ):

        st.session_state.page = "hospital_details"

# ==================================================
# MY APPOINTMENT PAGE
# ==================================================

elif st.session_state.page == "my_appointment":

    appointment = st.session_state.confirmed_appointment

    st.title("My Appointment")

    st.write(
        f"Booking ID: {appointment['booking_id']}"
    )

    st.write(
        f"Hospital: {appointment['hospital']}"
    )

    st.write(
        f"Doctor: {appointment['doctor']}"
    )

    st.write(
        f"Specialty: {appointment['specialty']}"
    )

    st.write(
        f"Date: {appointment['date']}"
    )

    st.write(
        f"Time: {appointment['time']}"
    )

    st.write(
        f"Patient: {appointment['patient_name']}"
    )

    st.write(
        f"Phone: {appointment['phone']}"
    )

    if appointment["email"].strip():

        st.write(
            f"Email: {appointment['email']}"
        )

    st.divider()

    if st.button(
        "Cancel Appointment",
        use_container_width=True
    ):
        st.session_state.confirmed_appointment = None
        st.session_state.page = "appointment_cancelled"
    if st.button(
        "Back to Confirmation",
        use_container_width=True
    ):
        st.session_state.page = "appointment_confirmation"

# ==================================================
# APPOINTMENT CANCELLED PAGE
# ==================================================

elif st.session_state.page == "appointment_cancelled":

    st.title("Appointment Cancelled")

    st.write(
        "Your appointment has been cancelled."
    )

    if st.button(
        "Back to Home",
        use_container_width=True
    ):
        st.session_state.page = "home"

# ==================================================
# ONLINE CONSULTATION PAGE
# ==================================================

elif st.session_state.page == "online_consultation":

    hospital = st.session_state.selected_hospital

    st.title("Online Consultation")

    st.write(
        f"Hospital: {hospital['name']}"
    )

    st.write(
        "Online consultation is available for this hospital."
    )

    st.divider()

    if st.button(
        "Continue",
        use_container_width=True
    ):
        st.write(
            "Online consultation booking will be added later."
        )

    if st.button(
        "Back to Hospital",
        use_container_width=True
    ):
        st.session_state.page = "hospital_details"

# ==================================================
# HOME VISIT PAGE
# ==================================================

elif st.session_state.page == "home_visit":

    hospital = st.session_state.selected_hospital

    st.title("Home Visit")

    st.write(
        f"Hospital: {hospital['name']}"
    )

    st.write(
        "Book a healthcare professional to visit your home."
    )

    st.divider()

    st.subheader("Select Date")

    selected_date = st.date_input(
        "Visit Date",
        key="home_visit_date"
    )

    st.subheader("Select Time")

    available_times = [
        "10:00 AM",
        "11:00 AM",
        "12:00 PM",
        "2:00 PM",
        "3:00 PM",
        "4:00 PM"
    ]

    selected_time = st.selectbox(
        "Available Time",
        available_times,
        key="home_visit_time"
    )

    st.divider()

    st.subheader("Patient Details")

    patient_name = st.text_input(
        "Patient Name",
        key="home_visit_name"
    )

    patient_phone = st.text_input(
        "Phone Number",
        max_chars=10,
        key="home_visit_phone"
    )

    patient_email = st.text_input(
        "Email (Optional)",
        key="home_visit_email"
    )

    st.divider()

    if st.button(
        "Confirm Home Visit",
        use_container_width=True
    ):

        if not patient_name.strip():

            st.error(
                "Please enter the patient's name."
            )

        elif not patient_phone.strip():

            st.error(
                "Please enter the phone number."
            )

        elif not patient_phone.isdigit():

            st.error(
                "Please enter a valid phone number."
            )

        elif len(patient_phone) != 10:

            st.error(
                "Phone number must contain 10 digits."
            )

        else:

            st.session_state.confirmed_appointment = {
                "booking_id": "HV-" + uuid.uuid4().hex[:8].upper(),
                "type": "Home Visit",
                "hospital": hospital["name"],
                "doctor": "Doctor will be assigned",
                "specialty": "Home Healthcare",
                "date": str(selected_date),
                "time": selected_time,
                "patient_name": patient_name,
                "phone": patient_phone,
                "email": patient_email
            }
            save_booking({
                "booking_id": st.session_state.confirmed_appointment["booking_id"],
                "booking_type": "Home Visit",
                "item_name": "Home Healthcare",
                "provider_name": hospital["name"],
                "location": hospital["location"],
                "booking_date": str(selected_date),
                "booking_time": selected_time,
                "patient_name": patient_name.strip(),
                "phone": patient_phone,
                "email": patient_email.strip()
            })

            st.session_state.page = "appointment_confirmation"

    if st.button(
        "Back to Hospital",
        use_container_width=True
    ):

        st.session_state.page = "hospital_details"