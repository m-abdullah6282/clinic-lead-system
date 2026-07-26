from datetime import datetime, timezone

from database.connection import clinics_collection


def create_clinic(clinic_data: dict):
    existing_clinic = clinics_collection.find_one(
        {
            "clinic_name": clinic_data.get("clinic_name"),
            "address": clinic_data.get("address"),
        }
    )

    if existing_clinic:
        return {
            "success": False,
            "message": "Clinic already exists",
        }

    clinic_data["created_at"] = datetime.now(timezone.utc)

    result = clinics_collection.insert_one(clinic_data)

    return {
        "success": True,
        "message": "Clinic saved successfully",
        "clinic_id": str(result.inserted_id),
    }


def create_multiple_clinics(clinics: list[dict]):
    saved = 0
    duplicates = 0

    for clinic in clinics:
        result = create_clinic(clinic)

        if result["success"]:
            saved += 1
        else:
            duplicates += 1

    return {
        "saved": saved,
        "duplicates": duplicates,
    }


def get_all_clinics():
    clinics = list(clinics_collection.find())

    for clinic in clinics:
        clinic["_id"] = str(clinic["_id"])

    return clinics


def get_clinics_by_city(city: str):
    clinics = list(
        clinics_collection.find({"city": city})
    )

    for clinic in clinics:
        clinic["_id"] = str(clinic["_id"])

    return clinics


def get_clinics_by_type(clinic_type: str):
    clinics = list(
        clinics_collection.find(
            {"clinic_type": clinic_type}
        )
    )

    for clinic in clinics:
        clinic["_id"] = str(clinic["_id"])

    return clinics