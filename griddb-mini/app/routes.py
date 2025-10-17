from flask import Blueprint, render_template, jsonify, request
import csv
import os

bp = Blueprint("bp", __name__)  # Blueprint 이름 bp

DATA_PATH = os.path.join(os.path.dirname(__file__), "../data/sample_nps.csv")


# -------------------------
# 페이지 라우트
# -------------------------
@bp.route("/")
def index():
    return render_template("index.html")


@bp.route("/query")
def query_page():
    return render_template("query.html")


@bp.route("/add")
def add_page():
    return render_template("add.html")


# -------------------------
# CSV 데이터 로드
# -------------------------
def load_csv():
    data = []
    with open(DATA_PATH, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            row["year"] = int(row["year"])
            row["month"] = int(row["month"])
            row["contribution"] = int(row["contribution"])
            row["benefit"] = int(row["benefit"])
            row["total"] = int(row["total"])
            data.append(row)
    return data


# -------------------------
# API: 데이터 조회
# -------------------------
@bp.route("/api/query/nps", methods=["GET"])
def query_data():
    data = load_csv()

    # 검색 필터
    name = request.args.get("name", "").strip()
    region = request.args.get("region", "").strip()
    year = request.args.get("year", "").strip()
    min_total = request.args.get("min_total", "").strip()
    max_total = request.args.get("max_total", "").strip()

    filtered = []
    for row in data:
        if name and name not in row["name"]:
            continue
        if region and region not in row["region"]:
            continue
        if year and str(row["year"]) != year:
            continue
        if min_total and row["total"] < int(min_total):
            continue
        if max_total and row["total"] > int(max_total):
            continue
        filtered.append(row)

    return jsonify(filtered)


# -------------------------
# API: 데이터 추가
# -------------------------
@bp.route("/api/insert/nps", methods=["POST"])
def insert_data():
    data = request.get_json()
    if not data:
        return jsonify({"error": "잘못된 데이터"}), 400

    # 총액 계산
    data["total"] = int(data.get("contribution", 0)) + int(data.get("benefit", 0))

    # CSV에 추가
    fieldnames = ["year", "month", "name", "region", "contribution", "benefit", "total"]
    with open(DATA_PATH, "a", newline="", encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writerow(data)

    return jsonify({"message": "데이터 추가 완료"})

@bp.route("/analysis")
def analysis_page():
    return render_template("analysis.html")
