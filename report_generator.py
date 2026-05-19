name=input("Enter student name: ")
backend=int(input("Enter Backend marks: "))
frontend=int(input("Enter Frontend marks: "))
design=int(input ("Enter Design marks: "))

def average(backend, frontend, design):
    average = (backend + frontend + design) / 3
    return average


def grades(average):
    

    if average >= 80:
        return "grade A"
    elif average >= 70:
        return "Grade B"
    elif average >= 60:
        return "Grade C"
    elif average >= 50:
        return "Grade D"
    else:
        return "E"


def report_generator(name,backend, frontend, design):
    average_marks = average(backend, frontend,design)
    grade = grades(average_marks)

    report = {
        'Name':name,
        'Backend':backend,
        'Frontend':frontend,
        'Design': design,
        'Average':average_marks,
        'Grades': grade
    }
    
    return report
student_report = report_generator(name, backend, frontend, design)
print(student_report)
