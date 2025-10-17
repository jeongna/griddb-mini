import csv

class TimeSeriesDB:
    def __init__(self):
        self.tables = {}

    def create_table(self, table_name, columns):
        if table_name not in self.tables:
            self.tables[table_name] = {"columns": columns, "rows": []}

    def insert(self, table_name, row):
        if table_name in self.tables:
            self.tables[table_name]["rows"].append(row)

    def query_all(self, table_name):
        if table_name in self.tables:
            return self.tables[table_name]["rows"]
        return []

    def load_csv(self, table_name, file_path):
        """CSV 파일을 읽어서 테이블에 자동 추가"""
        if table_name not in self.tables:
            raise ValueError("Table not found")
        with open(file_path, newline='', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                # 숫자는 int로 변환
                row_data = {k: int(v) if v.isdigit() else v for k,v in row.items()}
                self.insert(table_name, row_data)
