from SuccessRate import SuccessRate


class WantedSuccessRate(SuccessRate):
    def __init__(self,subjects,grades,desired_avg):
        super().__init__(subjects,grades)
        self.__desired_avg = desired_avg

    def average_grade(self):
        return self.__desired_avg