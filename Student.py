class Student:
    def __init__(self, full_name, group, age):
        self.__full_name = full_name
        self.__group = group
        self.__age = age

    def get_full_name(self):
        return self.__full_name
    def get_group(self):
        return self.__group
    def get_age(self):
        return self.__age

    def set_full_name(self, full_name):
        self.__full_name = full_name
    def set_group(self, group):
        self.__group = group
    def set_age(self, age):
        self.__age = age