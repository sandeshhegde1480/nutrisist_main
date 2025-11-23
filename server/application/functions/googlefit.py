import time
import requests
from ..models import GoogleFit
from . import utilityFunctions
from datetime import timedelta
import datetime

from icecream import ic

def fetch_calories(user):
    row8 = GoogleFit.objects.get(username=user)
    access_token = row8.google_fit_access_token

    headers = {
        'Authorization': f'Bearer {access_token}',
        'Content-Type': 'application/json'
    }

    # Set time range: last 7 days
    end_time = int(time.time() * 1000)
    start_time = end_time - (7 * 24 * 60 * 60 * 1000)

    body = {
        "aggregateBy": [{
            "dataTypeName": "com.google.calories.expended",
        }],
        "bucketByTime": { "durationMillis": 86400000 },  # Daily
        "startTimeMillis": start_time,
        "endTimeMillis": end_time
    }

    response = requests.post(
        'https://www.googleapis.com/fitness/v1/users/me/dataset:aggregate',
        headers=headers,
        json=body
    )

    if response.status_code != 200:
        ic({"error": "API call failed", "status": response.status_code, "details": response.text})
    if response.status_code == 401:
        ic({"error": "API call failed", "status": response.status_code, "details": response.text})
        return None

    data = response.json()
    # Parse calories
    daily_calories = []
    try:
        for bucket in data.get("bucket", []):
            dataset = bucket["dataset"][0]
            points = dataset.get("point", [])
            if points:
                calories = points[0]["value"][0]["fpVal"]
                daily_calories.append(calories)
            else:
                daily_calories.append(0.0)
        count=0
        avg = 0
        try:
            for i in daily_calories:
                if i > 0.0:
                    avg+=i
                    count+=1
            avg /=count
        except ZeroDivisionError as e:
            avg/=1

        data = {
            "user": user,
            "days": len(daily_calories),
            "daily_calories": daily_calories,
            "total_calories": round(sum(daily_calories), 2),
            "average_calories":avg
        }
        return data
    except Exception as e:
        ic(e)

def fetch_sleep(user):
    row8 = GoogleFit.objects.get(username=user)
    access_token = row8.google_fit_access_token
    headers = {
        'Authorization': f'Bearer {access_token}',
        'Content-Type': 'application/json'
    }

    # Time range: last 7 days in nanoseconds
    end_time_ns = int(time.time() * 1e9)
    start_time_ns = end_time_ns - (7 * 24 * 60 * 60 * 1_000_000_000)

    dataset_id = f"{start_time_ns}-{end_time_ns}"
    data_source_id = "raw:com.google.sleep.segment:com.noisefit:noise_activity - sleep"
    url = f"https://www.googleapis.com/fitness/v1/users/me/dataSources/{data_source_id}/datasets/{dataset_id}"

    response = requests.get(url, headers=headers)

    # Handle API failure
    if response.status_code != 200:
        ic({"error": "API call failed", "status": response.status_code, "details": response.text})
    if response.status_code == 401:
        ic({"error": "API call failed", "status": response.status_code, "details": response.text})
        return None

    sleep_data = response.json()
    # Parse raw sleep points and group by day
    sleep_summary = {}

    # Process all sleep segments
    for point in sleep_data.get("point", []):
        start = utilityFunctions.nanos_to_datetime(point["startTimeNanos"])
        end = utilityFunctions.nanos_to_datetime(point["endTimeNanos"])
        duration_minutes = (end - start).total_seconds() / 60

        sleep_day = start.date()
        if sleep_day not in sleep_summary:
            sleep_summary[sleep_day] = 0.0
        sleep_summary[sleep_day] += duration_minutes

    # Prepare final 7-day sleep report (previous 6 days + today)
    today = datetime.datetime.utcnow().date()
    last_7_days = [(today - datetime.timedelta(days=i)) for i in range(6, -1, -1)]  # 7 days in order

    # Create output with 0.0 for missing days
    final_sleep_report = {str(day): round(sleep_summary.get(day, 0.0), 2) for day in last_7_days}
    ic(final_sleep_report)
    daily_sleep = list(final_sleep_report.values())
    count = 0
    avg = 0
    try:
        for i in daily_sleep:
            if i > 0.0:
                avg += i
                count += 1
        avg /= count
    except ZeroDivisionError as e:
        avg/=1

    data = {
        "user": user,
        "days": len(daily_sleep),
        "daily_sleep_minutes": daily_sleep,
        "total_sleep_minutes": round(sum(daily_sleep), 2),
        "average_sleep_minutes": avg
    }
    ic(data)
    return data

def fetch_step(user):
    row8 = GoogleFit.objects.get(username=user)
    access_token = row8.google_fit_access_token  # Ensure this is valid!

    headers = {
        'Authorization': f'Bearer {access_token}',
        'Content-Type': 'application/json'
    }

    # Set time range: last 7 days
    now = int(time.time() * 1000)  # milliseconds
    midnight = datetime.datetime.combine(datetime.date.today(), datetime.time.min)
    midnight_ts = int(midnight.timestamp() * 1000)

    body = {
        "aggregateBy": [{"dataTypeName": "com.google.step_count.delta"}],
        "startTimeMillis": midnight_ts,
        "endTimeMillis": now
    }

    response = requests.post(
        'https://www.googleapis.com/fitness/v1/users/me/dataset:aggregate',
        headers=headers,
        json=body
    )

    if response.status_code != 200:
        ic({"error": "API call failed", "status": response.status_code, "details": response.text})
        response.raise_for_status()
    if response.status_code == 401:
        ic({"error": "API call failed", "status": response.status_code, "details": response.text})
        return None

    data = response.json()
    count = []
    for i in data['bucket']:
        for dataset in i['dataset']:
            for point in dataset.get('point', []):
                for val in point.get('value', []):
                    count.append(val.get('intVal', 0))

    return sum(count)

def get_datasource(user):
    import requests

    # Replace with your valid access token
    row8 = GoogleFit.objects.get(username=user)
    access_token = row8.google_fit_access_token

    # API endpoint to list data sources
    url = 'https://www.googleapis.com/fitness/v1/users/me/dataSources'
    # Authorization headers
    headers = {
        'Authorization': f'Bearer {access_token}',
        'Content-Type': 'application/json'
    }

    # Make the request
    response = requests.get(url, headers=headers)

    # Parse and print sleep-related data sources
    if response.status_code == 200:
        data_sources = response.json().get('dataSource', [])
        for source in data_sources:
            if 'sleep' in source.get('dataStreamId', '').lower():
                ic("---------")
                ic("Data Stream ID:", source.get('dataStreamId'))
                ic("Data Type:", source.get('dataType', {}).get('name'))
                ic("App:", source.get('application', {}).get('detailsUrl', 'Unknown'))
                ic("Data Stream Name:", source.get('dataStreamName', 'N/A'))
        return data_sources
    else:
        ic(f"Error {response.status_code}: {response.text}")
        return f"Error {response.status_code}: {response.text}"
