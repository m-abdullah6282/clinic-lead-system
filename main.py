from database.connection import test_connection

from database.clinic_repository import (
    create_multiple_clinics,
    get_all_clinics,
)

from exporters.export_service import (
    export_to_csv,
    export_to_excel,
    export_to_json,
)


mock_clinic_data = [
    {
        "clinic_name": "ABC Dental Clinic",
        "clinic_type": "Dental Clinic",
        "country": "Pakistan",
        "city": "Islamabad",
        "address": "Blue Area, Islamabad",
        "phone_number": "+92 300 1234567",
        "email": "info@abcdental.com",
        "website_available": True,
        "website_url": "https://example.com",
        "doctor_owner_name": "Dr. Ahmed Khan",
        "social_media_links": [
            "https://instagram.com/example",
            "https://facebook.com/example",
        ],
        "appointment_method": [
            "Phone Calls",
            "WhatsApp",
        ],
        "automation_status": "Manual",
        "google_rating": 4.5,
        "reviews_count": 120,
        "lead_priority": "High",
        "notes": "No chatbot or online booking system found.",
        "call_status": "Not Called",
        "follow_up_date": None,
    },
    {
        "clinic_name": "Skin Care Clinic",
        "clinic_type": "Skin Clinic",
        "country": "Pakistan",
        "city": "Lahore",
        "address": "Gulberg III, Lahore",
        "phone_number": "+92 301 9876543",
        "email": None,
        "website_available": True,
        "website_url": "https://example.com",
        "doctor_owner_name": "Dr. Sara Ahmed",
        "social_media_links": [
            "https://instagram.com/example",
        ],
        "appointment_method": [
            "Instagram Messages",
        ],
        "automation_status": "Semi Automated",
        "google_rating": 4.7,
        "reviews_count": 250,
        "lead_priority": "High",
        "notes": "Website form available but no chatbot found.",
        "call_status": "Not Called",
        "follow_up_date": None,
    },
]


def main():
    print("Testing MongoDB connection...")
    test_connection()

    print("\nSaving clinic data...")
    result = create_multiple_clinics(mock_clinic_data)
    print(result)

    print("\nFetching clinic data...")
    clinics = get_all_clinics()

    print(f"Total clinics found: {len(clinics)}")

    print("\nExporting data...")

    json_file = export_to_json(clinics)
    csv_file = export_to_csv(clinics)
    excel_file = export_to_excel(clinics)

    print(f"JSON exported: {json_file}")
    print(f"CSV exported: {csv_file}")
    print(f"Excel exported: {excel_file}")

    print("\nProcess completed successfully!")


if __name__ == "__main__":
    main()