class StudentInfo:
    def __init__(self, student, successRateImp, wantedSuccessRate):
        self.student = student
        self.successRate = successRateImp
        self.wantedSuccessRate = wantedSuccessRate

    def get_full_data(self):
        return {
            'студент': self.student.get_full_name(),
            'група': self.student.get_group(),
            'вік': self.student.get_age(),
            'реальна успішніть': self.successRate.grades,
            'предмети': self.successRate.subjects,
            'бажана успішність': self.wantedSuccessRate.average_grade(),
        }