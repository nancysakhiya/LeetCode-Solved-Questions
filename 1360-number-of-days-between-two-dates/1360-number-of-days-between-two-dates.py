class Solution:
    def countDate(self, date):
        y, m, d = map(int, date.split('-'))

        # count days in all prev years (start from 1971)
        total = 0
        for year in range(1971, y):
            if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
                total += 366
            else:
                total += 365

        months_day = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

        if (y % 400 == 0) or (y % 4 == 0 and y % 100 != 0):
            months_day[1] = 29

        # add days of prev months
        for month in range(m - 1):
            total += months_day[month]

        total += d

        return total


    def daysBetweenDates(self, date1: str, date2: str) -> int:
        """
        Total Days = 365*{Number of Previous Years} + Leap Days + Days in Current Year
        """

        return abs(self.countDate(date1) - self.countDate(date2)) 
        


        