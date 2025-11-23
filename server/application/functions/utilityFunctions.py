from bs4 import BeautifulSoup
import requests
import re
import json
from datetime import datetime, timedelta, timezone

def get_location(city):
    url = f"https://database.earth/countries/india/regions/karnataka/cities/{city}"
    page = requests.get(url)
    soup = BeautifulSoup(page.content, 'html')
    co_ord = soup.find_all('input')[0]['value'].split()
    location = co_ord[0][:5] + ',' + co_ord[1][:5]
    return location

def get_current_temperature(location):
    url = f'https://weather.com/en-IN/weather/today/l/{location}?par=google'
    page = requests.get(url)
    soup = BeautifulSoup(page.content,  features = 'lxml')
    temperature = soup.find('span',{'data-testid': 'TemperatureValue'}).text[:-1]
    return int(temperature)

def get_avg_temperature(location):
    url = f'https://weather.com/en-IN/weather/monthly/l/{location}?par=google'
    page = requests.get(url)
    soup = BeautifulSoup(page.content, 'html')
    temp_list = soup.find_all('td', class_='Almanac--tableItem--PJXi4')[8:10]
    temp = []
    for i in temp_list:
        temp.append(i.text)
    avg = []
    import re
    for i in temp:
        avg.append(int(re.findall(r'\d+', i)[0]))
    avg = sum(avg) / len(avg)
    return avg

def text_editor(text):
    try:
        pattern = r"```json(.*?)```"
        data = json.loads(re.search(pattern, text, re.DOTALL).group(1))
        return data
    except Exception as e:
        return text

def get_bmr(height, weight, age, gender):
    if gender == 'male':
        bmr = (10*int(weight)) + (6.25*int(height)) + (5*int(age)) + 5

    else:
        bmr = (10 * int(weight)) + (6.25 * int(height)) + (5 * int(age)) + 161
    return bmr

def get_today():
    ist = timezone(timedelta(hours=5, minutes=30))

    now_ist = datetime.now(ist)
    day_name = now_ist.strftime("%A")
    return day_name

def week_track():
    week = ['Sat', 'Fri', 'Thu', 'Wed', 'Tue', 'Mon', 'Sun']
    full_week = ['Saturday', 'Friday', 'Thursday', 'Wednesday', 'Tuesday', 'Monday', 'Sunday']
    fe = full_week.index(get_today())
    re = (fe+6)%7
    if fe>re:
        current_week = week[fe:].copy()
        current_week+=week[0:fe].copy()
    else:
        current_week = week[0:].copy()
    current_week.reverse()
    return current_week

def nanos_to_datetime(nanos):
    return datetime.utcfromtimestamp(int(nanos) / 1e9)


def stride_length(height_cm: float, weight_kg: float, age: int, sex: str, mode: str = "walk") -> float:
    """
    Estimate stride length (in cm) using height, weight, age, and sex.

    Parameters:
        height_cm: Height in centimeters
        weight_kg: Weight in kilograms
        age: Age in years
        sex: 'male' or 'female'
        mode: 'walk' or 'run'

    Returns:
        Estimated stride length in centimeters
    """
    # Base stride ratio
    base_factor = 0.415 if mode == "walk" else 0.65

    # Adjustments
    age_factor = 1 - 0.002 * max(age - 30, 0)  # decrease slightly with age > 30
    weight_factor = 1 + 0.001 * ((weight_kg / 70) - 1)  # small weight-based adjustment
    sex_factor = 1.03 if sex.lower() == "male" else 0.97  # men slightly longer stride

    # Final stride length
    stride = height_cm * base_factor * age_factor * weight_factor * sex_factor
    return round(stride, 2)*2/100