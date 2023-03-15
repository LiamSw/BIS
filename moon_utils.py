def age(date):
    # Date = (YY,MM,DD)
    # http://www.stargazing.net/david/moon/index29days.html
    # https://fbouf.fr/nav/ageDeLaLune.html
    ageOfMoon = 0
    firstMarsAge = {2013: 19, 2014:0 ,2015:10,2016:22,2017:2,2018:13,2019:24,2020:6,2021:17,2022:29,2023:9}
    year = date[0]
    month = date[1]
    day = date[2]
    if year in firstMarsAge and month > 3:
        ageOfMoon = firstMarsAge[year] + month-3 + day
    elif year-1 in firstMarsAge and month<=12:
        ageOfMoon = firstMarsAge[year-1] + month-3 + day
    elif year-1 in firstMarsAge and month<=2:
        ageOfMoon = firstMarsAge[year-1] + 10+month + day
    else:
        return 'Value not found'

    while ageOfMoon > 30:
        ageOfMoon = ageOfMoon-30

    return ageOfMoon

print(age((2013,8,15)))

