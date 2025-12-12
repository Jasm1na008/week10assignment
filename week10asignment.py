def parse_grades(raw_data):
    a = {}
    for i in raw_data:
        StudentName, Subject, Scores = i.split(",")
        Scores = int(Scores)
        if Subject not in a:
            a[Subject] = []
        a[Subject].append(Scores)
    return a

def print_averages(grade_dict):
    for Subject,Scores in grade_dict.items():
        average = sum(Scores) / len(Scores)
        print(f"{Subject} Average: {average:.2f}") 




raw_data = [
    "Alice,Math,85",
    "Bob,Physics,70",
    "Charlie,Math,90",
    "David,Chemistry,60",
    "Eve,Physics,88",
    "Frank,Math,75",
    "Grace,Chemistry,82",
    "Heidi,Physics,95"
]
grades = parse_grades(raw_data)
print_averages(grades)