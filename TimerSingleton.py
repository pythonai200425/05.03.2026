import time
# 1 timer
# another creation will make error
# can always get the timer
# when try to get the timer, if exist - get it, if not -> create

from datetime import datetime

class TimerSingleton:

    __instance = None  # private

    @classmethod
    def get_instance(cls):  # public
        if cls.__instance:
            return cls.__instance

        cls.__instance = TimerSingleton()
        cls.__instance.__start_time = datetime.now()
        return cls.__instance

    def get_time(self):
        return datetime.now() - self.__start_time

s1 = TimerSingleton.get_instance()
s2 = TimerSingleton.get_instance()
print(s1 == s2)
print(s1 is s2)
time.sleep(2)
print(s1.get_time())


