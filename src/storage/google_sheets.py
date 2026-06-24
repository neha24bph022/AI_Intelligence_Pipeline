import gspread
from google.oauth2.service_account import Credentials


class GoogleSheetsExporter:

    def __init__(self, sheet_name, creds_file="credentials.json"):

        scope = [
            "https://spreadsheets.google.com/feeds",
            "https://www.googleapis.com/auth/drive"
        ]

        creds = Credentials.from_service_account_file(
            creds_file,
            scopes=scope
        )

        self.client = gspread.authorize(creds)

        self.sheet = self.client.create(sheet_name)

    def get_or_create_worksheet(self, title):
        try:
            return self.sheet.worksheet(title)
        except:
            return self.sheet.add_worksheet(title=title, rows=1000, cols=20)

    def write_data(self, sheet_name, headers, rows):

        ws = self.get_or_create_worksheet(sheet_name)

        ws.clear()
        ws.append_row(headers)

        for row in rows:
            ws.append_row(row)

    def export_all(self, data):

        self.write_data("Startups", ["name", "employees"], data.get("startups", []))

        self.write_data("Products", ["startup", "pricing"], data.get("products", []))

        self.write_data("Research Papers", ["title", "authors", "url", "github", "stars"], data.get("papers", []))

        self.write_data("Jobs", ["company", "date", "remote", "role"], data.get("jobs", []))

        self.write_data("News", ["title", "date", "source"], data.get("news", []))

        self.write_data("Entity Mapping Log", ["raw", "canonical"], data.get("entity_log", []))

        return self.sheet