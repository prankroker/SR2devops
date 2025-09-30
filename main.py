from DataSaveToJson import DataSaveToJson
from Student import Student
from StudentInfo import StudentInfo
from SuccessRateImp import SuccessRateImp
from WantedSuccessRate import WantedSuccessRate

student = Student("Ігор","34","20")

successRate = SuccessRateImp(
    ['C++', 'Java'],
    [80,75]
)

desiredSuccessRate = WantedSuccessRate(
['C++', 'Java'],
    [80,75],
    95
)

info = StudentInfo(student,successRate,desiredSuccessRate)

print(info.get_full_data())

saver = DataSaveToJson()
saver.save(info.get_full_data(),'Dziuba_PDM51_SR2.json')