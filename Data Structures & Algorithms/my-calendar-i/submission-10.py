class MyCalendar:
    
    def __init__(self):
        self.calendar = []
        self.n = 0

    def book(self, startTime: int, endTime: int) -> bool:
        if self.n == 0:
            self.calendar.append((startTime, endTime))
            self.n += 1
            return True

        if endTime <= self.calendar[0][0]:
            self.calendar.insert(0, ((startTime, endTime)))
            self.n += 1
            return True
        if startTime >= self.calendar[-1][1]:
            self.calendar.append((startTime, endTime))
            self.n += 1
            return True

        l = 0
        r = self.n - 2
        while l <= r:
            mid = (l + r) // 2
            if startTime >= self.calendar[mid][1] and endTime <= self.calendar[mid+1][0]:
                self.calendar.insert(mid+1, (startTime, endTime))
                self.n += 1
                return True
            elif startTime < self.calendar[mid][1]:
                r = mid - 1
            else:
                l = mid + 1

        return False

        


# Your MyCalendar object will be instantiated and called as such:
# obj = MyCalendar()
# param_1 = obj.book(startTime,endTime)