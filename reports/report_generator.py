from utils.score_utils import (
    calculate_average,
    classify_student
)

from datetime import datetime

from colorama import Fore



def display_student_scores(records):

    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return


    print("--- DANH SÁCH ĐIỂM SINH VIÊN ---")


    for index, student in enumerate(records, 1):

        avg = calculate_average(
            student["scores"]
        )

        level = classify_student(avg)


        print(
            f"{index}. "
            f"[{student['student_id']}] "
            f"{student['name']} | "
            f"Điểm: {student['scores']} | "
            f"ĐTB: {avg:.2f} - {level}"
        )



def export_learning_report(records):

    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return


    total = len(records)

    passed = 0
    failed = 0


    for student in records:

        avg = calculate_average(
            student["scores"]
        )


        if avg >= 5:
            passed += 1

        else:
            failed += 1



    with open(
        "learning_report.txt",
        "w",
        encoding="utf-8"
    ) as file:


        file.write(
            "BÁO CÁO HỌC TẬP\n"
        )


        file.write(
            f"Thời gian: {datetime.now()}\n"
        )


        file.write(
            f"Tổng sinh viên: {total}\n"
        )


        file.write(
            f"Đạt yêu cầu: {passed}\n"
        )


        file.write(
            f"Cần cải thiện: {failed}\n"
        )



    print(
        Fore.GREEN +
        ">> Đã xuất báo cáo ra file learning_report.txt"
    )