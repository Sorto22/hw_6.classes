
class Student:
    all_students_list = []
    
    def __init__(self, surname, name, gender):
        self._name = name
        self._surname = surname
        self.__gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}
        Student.all_students_list.append(self)
        
    def add_courses(self, course_name):
        self.finished_courses.append(course_name)
        
    def rate_lecture(self, lecturer, course, grade):
        if (isinstance(lecturer, Lecturer) and course in lecturer.courses_attached and course in self.courses_in_progress and grade in range(1, 11)):
            if course in lecturer.grades:
                lecturer.grades[course] += [grade]
            else:
                lecturer.grades[course] = [grade]
        else:
            return 'Ошибка'
    
    def _average_grade(self):
        if self.grades:
            __all_grades = [grd for sub_grd in self.grades.values() for grd in sub_grd]
        else:
            return 0
        return sum(__all_grades) / len(__all_grades)
    
    def __str__(self):
        return f"""Имя: {self._name}
Фамилия: {self._surname}
Средняя оценка за домашние заания: {self._average_grade()}
Курсы в процессе изучения: {', '.join(self.courses_in_progress)}
Завершенные курсы: {', '.join(self.finished_courses)}
"""      
 
    def __lt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self._average_grade < other._average_grade
    
    def __le__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self._average_grade <= other._average_grade
    
    def __gt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self._average_grade > other._average_grade
    
    def __ge__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self._average_grade >= other._average_grade 
    
    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self._average_grade == other._average_grade
    
    def __ne__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self._average_grade != other._average_grade   

            
class Mentor:
    def __init__(self, name, surname):
        self._name = name
        self._surname = surname
        self.courses_attached = []
                                                                                                                
class Lecturer(Mentor):
    all_lecturers_list = []
    
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}
        Lecturer.all_lecturers_list.append(self)

    def _average_grade(self):
        if self.grades:
            __all_grades = [grd for sub_grd in self.grades.values() for grd in sub_grd]
        else:
            return 0
        return sum(__all_grades) / len(__all_grades)
    
    def __str__(self):
        return f"""Имя: {self._name}
Фамилия: {self._surname}
Средняя оценка за лекции: {self._average_grade()}
"""

    def __lt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self._average_grade < other._average_grade
    
    def __le__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self._average_grade <= other._average_grade
    
    def __gt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self._average_grade > other._average_grade
    
    def __ge__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self._average_grade >= other._average_grade 
    
    def __eq__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self._average_grade == other._average_grade
    
    def __ne__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self._average_grade != other._average_grade


class Reviewer(Mentor):
    def __str__(self):
        return f"""Имя: {self._name}
Фамилия: {self._surname}
"""
    def hw_rate(self, student, course, grade):
        if (isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress):
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'
    

def average_student(all_students_list, course):
    for student in all_students_list:
        if course in student.grades and student.grades[course]:
            print(f""" Студент 
{student._surname} {student._name} 
Курс: {course} - средний балл за домашние задания: {sum(student.grades[course]) / len(student.grades[course])}
""")
        else:
            print(f'На курсе: {course} нет оценок за домашние работы')
        
def average_lecturer(all_lecturers_list, course):
    for lecturer in all_lecturers_list:
        if course in lecturer.grades and lecturer.grades[course]:
            print(f""" Лектор 
{lecturer._surname} {lecturer._name} 
Ведет курс: {course} - средний балл за лекции: {sum(lecturer.grades[course]) / len(lecturer.grades[course])}
""")
        else:
            return print(f'За курс: {course} нет оценок у лекторов')
    
    
student_1 = Student('Алёхина', 'Ольга', 'Ж')
student_1.courses_in_progress += ['Python', 'Java']

student_2 = Student('Алёхин', 'Ольг', 'М')   
student_2.courses_in_progress += ['Python']
student_2.finished_courses += ['C++']

lecturer_1 = Lecturer('Иван', 'Иванов')
lecturer_1.courses_attached += ['Python', 'C++']

lecturer_2 = Lecturer('Борис', 'Борисов')
lecturer_2.courses_attached += ['Python', 'Java']

reviewer_1 = Reviewer('Пётр', 'Петров')
reviewer_1.courses_attached += ['Python', 'C++']

reviewer_2 = Reviewer('Семен', 'Семенов')
reviewer_2.courses_attached += ['Java', 'C++']

student_1.rate_lecture(lecturer_1, 'Python', 7)
student_1.rate_lecture(lecturer_1, 'Python', 10)
student_1.rate_lecture(lecturer_2, 'Java', 8)

student_2.rate_lecture(lecturer_1, 'Python', 9)
student_2.rate_lecture(lecturer_2, 'Python', 9)
student_2.rate_lecture(lecturer_1, 'Python', 10)
student_2.rate_lecture(lecturer_2, 'Python', 10)

reviewer_1.hw_rate(student_1, 'Python', 8)
reviewer_1.hw_rate(student_1, 'Python', 9)
reviewer_1.hw_rate(student_2, 'Python', 10)
reviewer_1.hw_rate(student_2, 'Python', 10)

reviewer_2.hw_rate(student_1, 'Java', 7)
reviewer_2.hw_rate(student_1, 'Java', 9)

average_student(Student.all_students_list, 'Python')

average_lecturer(Lecturer.all_lecturers_list, 'Python')



