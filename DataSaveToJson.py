import json

from DataSave import DataSave


class DataSaveToJson(DataSave):
    def save(self, data, filename):
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)
        print(f"Дані збережено у JSON-файл: {filename}")