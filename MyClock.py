

class MyClock(object):

    counter = 0

    def __init__(self):
        if MyClock.counter > 0:
            raise Exception('cannot create more than 1')
        print("new clock")
        MyClock.counter += 1


clock1 = MyClock()
clock2 = MyClock()
# clock2 = MyClock()  # Error