import json
import os

import pandas as pd


EXPORT_DIRECTORY = "exports"


def ensure_export_directory():
    os.makedirs(EXPORT_DIRECTORY, exist_ok=True)


def prepare_data_for_export(clinics: list[dict]):
    export_data = []

    for clinic in clinics:
        clinic_copy = clinic.copy()

        if "_id" in clinic_copy:
            clinic_copy["lead_id"] = clinic_copy.pop("_id")

        if "created_at" in clinic_copy:
            clinic_copy["created_at"] = str(
                clinic_copy["created_at"]
            )

        export_data.append(clinic_copy)

    return export_data


def export_to_json(clinics: list[dict]):
    ensure_export_directory()

    data = prepare_data_for_export(clinics)

    file_path = f"{EXPORT_DIRECTORY}/clinics.json"

    with open(
        file_path,
        "w",
        encoding="utf-8",
    ) as file:
        json.dump(
            data,
            file,
            indent=4,
            ensure_ascii=False,
        )

    return file_path


def export_to_csv(clinics: list[dict]):
    ensure_export_directory()

    data = prepare_data_for_export(clinics)

    dataframe = pd.DataFrame(data)

    file_path = f"{EXPORT_DIRECTORY}/clinics.csv"

    dataframe.to_csv(
        file_path,
        index=False,
    )

    return file_path


def export_to_excel(clinics: list[dict]):
    ensure_export_directory()

    data = prepare_data_for_export(clinics)

    dataframe = pd.DataFrame(data)

    file_path = f"{EXPORT_DIRECTORY}/clinics.xlsx"

    dataframe.to_excel(
        file_path,
        index=False,
    )

    return file_path