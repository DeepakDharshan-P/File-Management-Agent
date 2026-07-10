from pathlib import Path

def read_file(path: str) -> dict:
    """Read a text file."""
    return {
        "content": Path(path).read_text()
    }

def write_file(path: str, content: str) -> dict:
    """Write content to a text file."""
    Path(path).write_text(content)
    return {
        "status": "saved"
    }
def create_python_file(path: str, code: str) -> dict:
    """
    Create a new Python (.py) file.

    Args:
        path: Path of the Python file (e.g., app.py or src/main.py).
        code: Python source code to write into the file.

    Returns:
        Dictionary containing the operation status.
    """
    try:
        file_path = Path(path)

        # Ensure the extension is .py
        if file_path.suffix != ".py":
            return {
                "status": "error",
                "message": "Only .py files are supported."
            }

        # Create parent directories if they don't exist
        file_path.parent.mkdir(parents=True, exist_ok=True)

        # Write the code
        file_path.write_text(code, encoding="utf-8")

        return {
            "status": "success",
            "message": f"Python file '{path}' created successfully."
        }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }
import json
import csv


def create_pdf_file(path: str, content: str) -> dict:
    """
    Create a PDF file.
    Requires: pip install reportlab
    """
    try:
        from reportlab.pdfgen import canvas # type: ignore

        file_path = Path(path)

        if file_path.suffix != ".pdf":
            return {
                "status": "error",
                "message": "Only .pdf files are supported."
            }

        file_path.parent.mkdir(parents=True, exist_ok=True)

        c = canvas.Canvas(str(file_path))

        y = 800
        for line in content.split("\n"):
            c.drawString(40, y, line)
            y -= 20

        c.save()

        return {
            "status": "success",
            "message": f"PDF file '{path}' created successfully."
        }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }


def create_csv_file(path: str, rows: list) -> dict:
    """
    Create a CSV file.

    rows example:
    [
        ["Name", "Age"],
        ["John", 25],
        ["Alice", 30]
    ]
    """
    try:
        file_path = Path(path)

        if file_path.suffix != ".csv":
            return {
                "status": "error",
                "message": "Only .csv files are supported."
            }

        file_path.parent.mkdir(parents=True, exist_ok=True)

        with open(file_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerows(rows)

        return {
            "status": "success",
            "message": f"CSV file '{path}' created successfully."
        }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }


def create_json_file(path: str, data: dict) -> dict:
    """
    Create a JSON file.
    """
    try:
        file_path = Path(path)

        if file_path.suffix != ".json":
            return {
                "status": "error",
                "message": "Only .json files are supported."
            }

        file_path.parent.mkdir(parents=True, exist_ok=True)

        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)

        return {
            "status": "success",
            "message": f"JSON file '{path}' created successfully."
        }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }


def create_html_file(path: str, html: str) -> dict:
    """
    Create an HTML file.
    """
    try:
        file_path = Path(path)

        if file_path.suffix != ".html":
            return {
                "status": "error",
                "message": "Only .html files are supported."
            }

        file_path.parent.mkdir(parents=True, exist_ok=True)

        file_path.write_text(html, encoding="utf-8")

        return {
            "status": "success",
            "message": f"HTML file '{path}' created successfully."
        }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }