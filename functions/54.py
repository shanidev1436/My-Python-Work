def grade(avg):

    if avg >= 80:
        return "A"
    elif avg >= 70:
        return "B"
    elif avg >= 60:
        return "C"
    else:
        return "F"


def report_card(name, *marks):

    total = sum(marks)
    average = total / len(marks)
    student_grade = grade(average)

    return f"{name}: total {total}, average {average:.1f}, grade {student_grade}"


print(report_card("Ayesha", 78, 85, 92))