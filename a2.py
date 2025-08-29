import random
import time

def getRandomDate(startDate, endDate):

    print("Printing random date between", startDate, "and", endDate)

    randomGenerator = random.random()

    dateFormat = '%m/%d/%Y'

    starttime = time.mktime(time.strptime(startDate, dateFormat))

    # time.strptime(startDate, dateFormat) → converts the startDate string into a structured time object.
    # time.mktime(...) → converts that structured time into seconds since Jan 1, 1970 (Unix timestamp).
    # So starttime = numeric value of the start date in seconds.

    endtime = time.mktime(time.strptime(endDate, dateFormat))

    # Same as above, but converts the endDate into seconds.
    # So endtime = numeric value of the end date in seconds.

    randomTime = starttime + randomGenerator * (endtime - starttime)

    # (endtime - starttime) = total seconds between start and end date.
    # randomGenerator * (endtime - starttime) = picks a random portion of that time range.
    # starttime + ... shifts it forward so it falls between start and end.

    randomDate = time.strftime(dateFormat, time.localtime(randomTime))

    # time.localtime(randomTime) → converts the random timestamp back into a structured time object.
    # time.strftime(dateFormat, ...) → converts that structured time into a readable date string in MM/DD/YYYY format.
    # Example output: "05/23/2022".

    return randomDate

print("Random Date = ", getRandomDate("10/1/2024", "12/31/2025"))
