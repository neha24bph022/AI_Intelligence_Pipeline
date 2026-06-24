import os
import json


class LocalExporter:

    def __init__(self, output_dir="output"):
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)

    def save_json(self, name, data):

        path = os.path.join(self.output_dir, f"{name}.json")

        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)

        return path

    def export_all(self, data):

        files = {}

        files["startups"] = self.save_json("startups", data.get("startups", []))
        files["products"] = self.save_json("products", data.get("products", []))
        files["papers"] = self.save_json("papers", data.get("papers", []))
        files["jobs"] = self.save_json("jobs", data.get("jobs", []))
        files["news"] = self.save_json("news", data.get("news", []))
        files["entity_log"] = self.save_json("entity_log", data.get("entity_log", []))

        return files