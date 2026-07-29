GUESSES_PER_SECOND = 1000_000_000
SECONDS_PER_MINUTE = 60
SECONDS_PER_HOUR = SECONDS_PER_MINUTE * 60
SECONDS_PER_DAY = SECONDS_PER_HOUR * 24
SECONDS_PER_YEAR = SECONDS_PER_DAY * 365


def calculate_crack_time(entropy):

    crack_time = (pow(2,entropy)) / (2*GUESSES_PER_SECOND)

    years = int(crack_time // SECONDS_PER_YEAR)
    remaining = crack_time%SECONDS_PER_YEAR

    days = int(remaining // SECONDS_PER_DAY)
    remaining = remaining % SECONDS_PER_DAY

    hours = int(remaining // SECONDS_PER_HOUR)
    remaining = remaining % SECONDS_PER_HOUR

    minutes = int(remaining // SECONDS_PER_MINUTE)
    remaining = remaining % SECONDS_PER_MINUTE

    seconds = remaining

    return years, days, hours, minutes, seconds



