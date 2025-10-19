
class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}
        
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
            all_grades = [grd for sub_grd in self.grades.values() for grd in sub_grd]
        else:
            return 0
        return sum(all_grades) / len(all_grades)
    
    def __str__(self):
        return f"""Имя: {self.name}
Фамилия: {self.surname}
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
        self.name = name
        self.surname = surname
        self.courses_attached = []
                                                                                                                
class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def _average_grade(self):
        if self.grades:
            all_grades = [grd for sub_grd in self.grades.values() for grd in sub_grd]
        else:
            return 0
        return sum(all_grades) / len(all_grades)
    
    def __str__(self):
        return f"""Имя: {self.name}
Фамилия: {self.surname}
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
        return f"""Имя: {self.name}
Фамилия: {self.surname}
"""
    def hw_rate(self, student, course, grade):
        if (isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress):
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'
    

