
import csv
import io

from flask import Flask, render_template, request
from connectors.csv_import import import_csv


app = Flask(__name__)


# Display the dashboard homepage
@app.route("/")
def home():
    return render_template("index.html")


# Handle uploaded CSV files
@app.route("/upload", methods=["POST"])
def upload():

    file = request.files.get("file")

    # Check whether a file was selected
    if not file or file.filename == "":
        return render_template(
            "index.html",
            error="Please select a CSV file."
        )

    # Check whether the uploaded file is a CSV
    if not file.filename.lower().endswith(".csv"):
        return render_template(
            "index.html",
            error="Please upload a CSV file only."
        )

    try:
        # Convert uploaded file into readable text
        text_file = io.TextIOWrapper(
            file.stream,
            encoding="utf-8-sig",
            newline=""
        )

        # Import and validate CSV records
        all_rows, valid_rows, missing_rows = import_csv(text_file)

        # Display all records and summary on dashboard
        return render_template(
            "index.html",
            all_rows=all_rows,
            total_records=len(all_rows),
            valid_records=len(valid_rows),
            missing_records=len(missing_rows)
        )

    except (ValueError, UnicodeDecodeError, csv.Error) as error:

        return render_template(
            "index.html",
            error=str(error)
        )


# Start the Flask application
if __name__ == "__main__":
    app.run(debug=True)
