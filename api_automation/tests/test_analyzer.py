import pytest
import requests

from config import *


def upload_file(
    file_path,
    headers=None,
    data=None
):

    if file_path.endswith(".docx"):
        mime_type = (
            "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
        )
    elif file_path.endswith(".pdf"):
        mime_type = "application/pdf"
    else:
        mime_type = "text/plain"

    with open(file_path, "rb") as f:

        files = {
            "file": (
                file_path.split("\\")[-1],
                f,
                mime_type
            )
        }

        return requests.post(
            f"{BASE_URL}{ANALYZE_ENDPOINT}",
            headers=headers,
            data=data,
            files=files
        )


def test_valid_docx_upload(
    auth_headers,
    job_description
):

    response = upload_file(
        "test_data/sample_resume.docx",
        auth_headers,
        job_description
    )

    print("\nSTATUS:", response.status_code)
    print("BODY:", response.text)

    assert response.status_code == 200


@pytest.mark.parametrize(
    "headers",
    [
        {},
        {"Authorization": ""},
        {"Authorization": "Bearer invalidtoken"}
    ]
)
def test_invalid_token_scenarios(headers):

    response = upload_file(
        "test_data/sample_resume.docx",
        headers
    )

    assert response.status_code in [401, 403]


def test_invalid_file(auth_headers):

    response = upload_file(
        "test_data/sample_upload_test.txt",
        auth_headers
    )

    print("\nSTATUS:", response.status_code)
    print("BODY:", response.text)

    assert response.status_code in [400, 415]


def test_multiple_files(auth_headers):

    with open(
        "test_data/sample_resume.docx",
        "rb"
    ) as docx_file, open(
        "test_data/shahid_res.pdf",
        "rb"
    ) as pdf_file:

        files = [
            (
                "file",
                (
                    "sample_resume.docx",
                    docx_file,
                    "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
                )
            ),
            (
                "file",
                (
                    "shahid_res.pdf",
                    pdf_file,
                    "application/pdf"
                )
            )
        ]

        response = requests.post(
            f"{BASE_URL}{ANALYZE_ENDPOINT}",
            headers=auth_headers,
            files=files
        )

    print("\nSTATUS:", response.status_code)
    print("BODY:", response.text)

    assert response.status_code in [400, 422]


def test_response_schema(
    auth_headers,
    job_description
):

    response = upload_file(
        "test_data/sample_resume.docx",
        auth_headers,
        job_description
    )

    print("\nSTATUS:", response.status_code)
    print("BODY:", response.text)

    assert response.status_code == 200

    body = response.json()

    assert "skills" in body
    assert "atsScore" in body
    assert "sectionFeedback" in body
    assert "suggestions" in body
    assert "missingKeywords" in body

    assert isinstance(body["skills"], dict)
    assert isinstance(body["atsScore"], int)
    assert isinstance(body["suggestions"], list)
    assert isinstance(body["missingKeywords"], list)