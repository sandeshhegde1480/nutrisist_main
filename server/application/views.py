from .functions import profileFunctions,utilityFunctions, googlefit, survey, reports, caloryFunctions, exercise
from .forms import CreateUserForm, ContactForm
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from .models import Profile, Physique, FoodHabit, Target, DietMemory, Work, CalorieChart, Temperature, GoogleFit, Genetics
import pandas as pd
import random
import datetime
import requests
from django.shortcuts import redirect, render
from django.contrib.auth.decorators import login_required
from urllib.parse import urlencode
import time

from icecream import ic

# Google OAuth constants
GOOGLE_CLIENT_ID = "436488268296-kmpfs4ldtu81pnhon2f9n0jlemu29hmi.apps.googleusercontent.com"
GOOGLE_CLIENT_SECRET = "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"
REDIRECT_URI = "http://127.0.0.1:8000/google-fit/callback/"

SCOPES = [
  "https://www.googleapis.com/auth/fitness.activity.read",
  "https://www.googleapis.com/auth/fitness.blood_glucose.read",
  "https://www.googleapis.com/auth/fitness.blood_pressure.read",
  "https://www.googleapis.com/auth/fitness.heart_rate.read",
  "https://www.googleapis.com/auth/fitness.body.read",
  "https://www.googleapis.com/auth/fitness.body.read",
  "https://www.googleapis.com/auth/fitness.sleep.read",
  "https://www.googleapis.com/auth/fitness.body.read",
  "https://www.googleapis.com/auth/fitness.reproductive_health.read",
  "https://www.googleapis.com/auth/userinfo.profile",
];

api_key = 'AIzaSyBDZLtIXyKKHPtdYv3a8uiI3CK6PRU8FzU'

breakfast = pd.read_csv('H:\\proj\\server\\data\\breakfast.csv')
lunch = pd.read_csv('H:\\proj\\server\\data\\lunch.csv')
dinner = pd.read_csv('H:\\proj\\server\\data\\dinner.csv')

# breakfast
veg_breakfast = breakfast[breakfast.Type == 'Vegetarian']
veg_south_breakfast = veg_breakfast[veg_breakfast.Region == 'South']
veg_north_breakfast = veg_breakfast[veg_breakfast.Region == 'North']
non_veg_breakfast = breakfast[breakfast.Type == 'Non-Vegetarian']
non_veg_south_breakfast = non_veg_breakfast[non_veg_breakfast.Region == 'South']
non_veg_north_breakfast = non_veg_breakfast[non_veg_breakfast.Region == 'North']

# lunch
veg_lunch = lunch[lunch.Type == 'Vegetarian']
veg_south_lunch = veg_lunch[veg_lunch.Region == 'South']
veg_north_lunch = veg_lunch[veg_lunch.Region == 'North']
non_veg_lunch = lunch[lunch.Type == 'Non-Vegetarian']
non_veg_south_lunch = non_veg_lunch[non_veg_lunch.Region == 'South']
non_veg_north_lunch = non_veg_lunch[non_veg_lunch.Region == 'North']

# dinner
veg_dinner = dinner[dinner.Type == 'Vegetarian']
veg_south_dinner = veg_dinner[veg_dinner.Region == 'South']
veg_north_dinner = veg_dinner[veg_dinner.Region == 'North']
non_veg_dinner = dinner[dinner.Type == 'Non-Vegetarian']
non_veg_south_dinner = non_veg_dinner[non_veg_dinner.Region == 'South']
non_veg_north_dinner = non_veg_dinner[non_veg_dinner.Region == 'North']

def register(request):
    form = CreateUserForm()
    if request.method == "POST":
        form = CreateUserForm(request.POST)
        if form.is_valid():
            user = form.save()
            name = form.cleaned_data['username']
            email = form.cleaned_data['email']
            Profile.objects.create(
                username=user,
                name=name,
                email=email
            )
            Physique.objects.create(username=user)
            FoodHabit.objects.create(username=user)
            Target.objects.create(username=user)
            Work.objects.create(username=user)
            DietMemory.objects.create(username=user)
            CalorieChart.objects.create(username=user)
            Temperature.objects.create(username=user)
            GoogleFit.objects.create(username=user)
            Genetics.objects.create(username=user)

            messages.success(request, f"Account was created for {form.cleaned_data['username']}")
            return redirect('login')
    context = {'form': form}
    return render(request, 'register.html', context)
def login_page(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            messages.info(request, 'Username/Password is incorrect')
    return render(request, 'login.html')
def logout_page(request):
    logout(request)
    return redirect('login')

def about_page(request):
    return render(request, 'about.html')

def profile(request):
    user = request.user
    profile_ = Profile.objects.get(username=user)

    if profile_.dob is None:
        return redirect('edit-profile')

    context = profileFunctions.reflect_profile(request)
    return render(request, 'profile.html', context)

def edit_profile(request):
    context = profileFunctions.profile_edit(request)
    if context == 'done':
        return redirect('profile')
    return render(request, "edit_profile.html", context)

def delete_account(request):
    if request.user.is_authenticated:
        user = request.user
        user.delete()
    ic('Account deleted')
    return redirect('login')

def plan_diet(request):
    caloryFunctions.make_calorie_chart(request.user)
    bf = 'No'
    l = 'No'
    d = 'No'

    username = request.user
    row1 = Profile.objects.get(username=username)
    row2 = Physique.objects.get(username=username)
    row3 = FoodHabit.objects.get(username=username)
    row4 = Target.objects.get(username=username)
    row5 = Work.objects.get(username=username)
    row6 = CalorieChart.objects.get(username=username)
    row7 = DietMemory.objects.get(username=username)

    if row1.name is None or row1.dob is None or row1.mob_number is None or row2.weight is None or row2.height is None or row4.target_weight is None or row4.start_date is None or row5.work is None or row5.intensity is None:
        return redirect('edit-profile')
    else:
        if row7.last_query != datetime.datetime.now().date() or (row7.break_fast is None or row7.lunch is None or row7.dinner is None):
            row7.last_query = datetime.datetime.now().date()
            row7.save()
            if row3.food_type == 'veg' and row3.region == 'south':
                try:
                    # for breakfast
                    ic("BREAK FAST")
                    index1 = len(veg_south_breakfast)
                    memory1 = []
                    id1 = random.randint(0, index1 - 1)
                    if index1 > 7:
                        if len(row7.diet_memory1) == 63:
                            row7.diet_memory1 = '0'
                            row7.save()
                        if row7.diet_memory1 == '0':
                            row7.diet_memory1 = format(id1, '#09b')
                            row7.save()
                        binary_string = row7.diet_memory1
                        for i in range(0, len(binary_string), 9):
                            memory1.append(int(binary_string[i:i + 9], 2))
                        while id1 in memory1:
                            id1 = random.randint(0, index1 - 1)
                        row7.diet_memory1 += format(id1, '#09b')
                        row7.save()
                    ic(id1)
                    bf = veg_south_breakfast.iloc[id1]
                    ic(bf)

                    # for lunch
                    ic("LUNCH")
                    index2 = len(veg_south_lunch)
                    memory2 = []
                    id2 = random.randint(0, index2 - 1)
                    if index2 > 7:
                        if len(row7.diet_memory2) == 63:
                            row7.diet_memory2 = '0'
                            row7.save()
                        if row7.diet_memory2 == '0':
                            row7.diet_memory2 = format(id1, '#09b')
                            row7.save()
                        binary_string = row7.diet_memory2
                        for i in range(0, len(binary_string), 9):
                            memory2.append(int(binary_string[i:i + 9], 2))
                        while id2 in memory2:
                            id2 = random.randint(0, index2 - 1)
                        row7.diet_memory2 += format(id2, '#09b')
                        row7.save()
                    ic(id2)
                    l = veg_south_lunch.iloc[id2]
                    ic(l)

                    # for dinnerf
                    ic("DINNER")
                    index3 = len(veg_south_dinner)
                    memory3 = []
                    id3 = random.randint(0, index3 - 1)
                    if index3 > 7:
                        if len(row7.diet_memory3) == 63:
                            row7.diet_memory3 = '0'
                            row7.save()
                        if row7.diet_memory3 == '0':
                            row7.diet_memory3 = format(id3, '#09b')
                            row7.save()
                        binary_string = row7.diet_memory3
                        for i in range(0, len(binary_string), 9):
                            memory3.append(int(binary_string[i:i + 9], 2))
                        while id3 in memory3:
                            id3 = random.randint(0, index3 - 1)
                        row7.diet_memory3 += format(id3, '#09b')
                        row7.save()
                    ic(id3)
                    d = veg_south_dinner.iloc[id3]
                    ic(d)
                except Exception as e:
                    ic(e)

            elif row3.food_type == 'veg' and row3.region == 'north':
                try:
                    # for breakfast
                    ic("BREAK FAST")
                    index1 = len(veg_north_breakfast)
                    memory1 = []
                    id1 = random.randint(0, index1 - 1)
                    if index1 > 7:
                        if len(row7.diet_memory1) == 63:
                            row7.diet_memory1 = '0'
                            row7.save()
                        if row7.diet_memory1 == '0':
                            row7.diet_memory1 = format(id1, '#09b')
                            row7.save()
                        binary_string = row7.diet_memory1
                        for i in range(0, len(binary_string), 9):
                            memory1.append(int(binary_string[i:i + 9], 2))
                        while id1 in memory1:
                            id1 = random.randint(0, index1 - 1)
                        row7.diet_memory1 += format(id1, '#09b')
                        row7.save()
                    ic(id1)
                    bf = veg_north_breakfast.iloc[id1]
                    ic(bf)

                    # for lunch
                    ic("LUNCH")
                    index2 = len(veg_north_lunch)
                    memory2 = []
                    id2 = random.randint(0, index2 - 1)
                    if index2 > 7:
                        if len(row7.diet_memory2) == 63:
                            row7.diet_memory2 = '0'
                            row7.save()
                        if row7.diet_memory2 == '0':
                            row7.diet_memory2 = format(id1, '#09b')
                            row7.save()
                        binary_string = row7.diet_memory2
                        for i in range(0, len(binary_string), 9):
                            memory2.append(int(binary_string[i:i + 9], 2))
                        while id2 in memory2:
                            id2 = random.randint(0, index2 - 1)
                        row7.diet_memory2 += format(id2, '#09b')
                        row7.save()
                    ic(id2)
                    l = veg_north_lunch.iloc[id2]
                    ic(l)

                    # for dinner
                    ic("DINNER")
                    index3 = len(veg_north_dinner)
                    memory3 = []
                    id3 = random.randint(0, index3 - 1)
                    if index3 > 7:
                        if len(row7.diet_memory3) == 63:
                            row7.diet_memory3 = '0'
                            row7.save()
                        if row7.diet_memory3 == '0':
                            row7.diet_memory3 = format(id3, '#09b')
                            row7.save()
                        binary_string = row7.diet_memory3
                        for i in range(0, len(binary_string), 9):
                            memory3.append(int(binary_string[i:i + 9], 2))
                        while id3 in memory3:
                            id3 = random.randint(0, index3 - 1)
                        row7.diet_memory3 += format(id3, '#09b')
                        row7.save()
                    ic(id3)
                    d = veg_north_dinner.iloc[id3]
                    ic(d)
                except Exception as e:
                    ic(e)

            elif row3.food_type == 'non_veg' and row3.region == 'south':
                try:
                    # for breakfast
                    ic("BREAK FAST")
                    index1 = len(non_veg_south_breakfast)
                    memory1 = []
                    id1 = random.randint(0, index1 - 1)
                    if index1 > 7:
                        if len(row7.diet_memory1) == 63:
                            row7.diet_memory1 = '0'
                            row7.save()
                        if row7.diet_memory1 == '0':
                            row7.diet_memory1 = format(id1, '#09b')
                            row7.save()
                        binary_string = row7.diet_memory1
                        for i in range(0, len(binary_string), 9):
                            memory1.append(int(binary_string[i:i + 9], 2))
                        while id1 in memory1:
                            id1 = random.randint(0, index1 - 1)
                        row7.diet_memory1 += format(id1, '#09b')
                        row7.save()
                    ic(id1)
                    bf = non_veg_south_breakfast.iloc[id1]
                    ic(bf)

                    # for lunch
                    ic("LUNCH")
                    index2 = len(non_veg_south_lunch)
                    memory2 = []
                    id2 = random.randint(0, index2 - 1)
                    if index2 > 7:
                        if len(row7.diet_memory2) == 63:
                            row7.diet_memory2 = '0'
                            row7.save()
                        if row7.diet_memory2 == '0':
                            row7.diet_memory2 = format(id1, '#09b')
                            row7.save()
                        binary_string = row7.diet_memory2
                        for i in range(0, len(binary_string), 9):
                            memory2.append(int(binary_string[i:i + 9], 2))
                        while id2 in memory2:
                            id2 = random.randint(0, index2 - 1)
                        row7.diet_memory2 += format(id2, '#09b')
                        row7.save()
                    ic(id2)
                    l = non_veg_south_lunch.iloc[id2]
                    ic(l)

                    # for dinner
                    ic("DINNER")
                    index3 = len(non_veg_south_dinner)
                    memory3 = []
                    id3 = random.randint(0, index3 - 1)
                    if index3 > 7:
                        if len(row7.diet_memory3) == 63:
                            row7.diet_memory3 = '0'
                            row7.save()
                        if row7.diet_memory3 == '0':
                            row7.diet_memory3 = format(id3, '#09b')
                            row7.save()
                        binary_string = row7.diet_memory3
                        for i in range(0, len(binary_string), 9):
                            memory3.append(int(binary_string[i:i + 9], 2))
                        while id3 in memory3:
                            id3 = random.randint(0, index3 - 1)
                        row7.diet_memory3 += format(id3, '#09b')
                        row7.save()
                    ic(id3)
                    d = non_veg_south_dinner.iloc[id3]
                    ic(d)
                except Exception as e:
                    ic(e)

            elif row3.food_type == 'non_veg' and row3.region == 'north':
                try:
                    # for breakfast
                    ic("BREAK FAST")
                    index1 = len(non_veg_north_breakfast)
                    memory1 = []
                    id1 = random.randint(0, index1 - 1)
                    if index1 > 7:
                        if len(row7.diet_memory1) == 63:
                            row7.diet_memory1 = '0'
                            row7.save()
                        if row7.diet_memory1 == '0':
                            row7.diet_memory1 = format(id1, '#09b')
                            row7.save()
                        binary_string = row7.diet_memory1
                        for i in range(0, len(binary_string), 9):
                            memory1.append(int(binary_string[i:i + 9], 2))
                        while id1 in memory1:
                            id1 = random.randint(0, index1 - 1)
                        row7.diet_memory1 += format(id1, '#09b')
                        row7.save()
                    ic(id1)
                    bf = non_veg_north_breakfast.iloc[id1]
                    ic(bf)

                    # for lunch
                    ic("LUNCH")
                    index2 = len(non_veg_north_lunch)
                    memory2 = []
                    id2 = random.randint(0, index2 - 1)
                    if index2 > 7:
                        if len(row7.diet_memory2) == 63:
                            row7.diet_memory2 = '0'
                            row7.save()
                        if row7.diet_memory2 == '0':
                            row7.diet_memory2 = format(id1, '#09b')
                            row7.save()
                        binary_string = row7.diet_memory2
                        for i in range(0, len(binary_string), 9):
                            memory2.append(int(binary_string[i:i + 9], 2))
                        while id2 in memory2:
                            id2 = random.randint(0, index2 - 1)
                        row7.diet_memory2 += format(id2, '#09b')
                        row7.save()
                    ic(id2)
                    l = non_veg_north_lunch.iloc[id2]
                    ic(l)

                    # for dinner
                    ic("DINNER")
                    index3 = len(non_veg_north_dinner)
                    memory3 = []
                    id3 = random.randint(0, index3 - 1)
                    if index3 > 7:
                        if len(row7.diet_memory3) == 63:
                            row7.diet_memory3 = '0'
                            row7.save()
                        if row7.diet_memory3 == '0':
                            row7.diet_memory3 = format(id3, '#09b')
                            row7.save()
                        binary_string = row7.diet_memory3
                        for i in range(0, len(binary_string), 9):
                            memory3.append(int(binary_string[i:i + 9], 2))
                        while id3 in memory3:
                            id3 = random.randint(0, index3 - 1)
                        row7.diet_memory3 += format(id3, '#09b')
                        row7.save()
                    ic(id3)
                    d = non_veg_north_dinner.iloc[id3]
                    ic(d)
                except Exception as e:
                    ic(e)

            ic('---------------------------------------------------------------------------')
            structure = '''
            {'Name': 'Name of the recipe',
            'Description':'Small description regarding the dish'
            'Ingredients':['ingredient1', 'ingredient2', 'ingredient3'],
            'Steps to cook':['step1', 'step2', 'step3' ]
            }
            '''
            query_breakfast = f'''
            Instruction:
            1. Provide the recipe of preparing the lunch, {bf['Main Food']}, which is {bf['Type']} {bf['Region']} dish with {bf['Side Dish']}. The complete recipe should be balanced in macronutrients and it ({bf['Main Food']} + {bf['Side Dish']}) should be approximately equal to {row6.breakfast}. 
            2. The output should have 3 sections and returned in {structure} structure.
            
            '''

            query_lunch = f'''
            Instruction:
            1. Provide the recipe of preparing the lunch, {l['Main Food']}, which is {l['Type']} {l['Region']} dish with {l['Side Dish']}. The complete recipe should be balanced in macronutrients and it ({l['Main Food']} + {l['Side Dish']}) should be approximately equal to {row6.lunch}. 
            2. The output should have 3 sections and returned in {structure} structure.
            '''

            query_dinner = f'''
            Instruction:
            1. Provide the recipe of preparing the lunch, {d['Main Food']}, which is {d['Type']} {l['Region']} dish with {d['Side Dish']}. The complete recipe should be balanced in macronutrients and it ({d['Main Food']} + {d['Side Dish']}) should be approximately equal to {row6.dinner}. 
            2. The output should have 3 sections and returned in {structure} structure.
            '''

            break_fast = ask_gemini(query_breakfast)
            lunch = ask_gemini(query_lunch)
            dinner = ask_gemini(query_dinner)

            row7.break_fast = break_fast
            row7.lunch = lunch
            row7.dinner = dinner
            row7.save()
            break_fast = utilityFunctions.text_editor(row7.break_fast)
            lunch = utilityFunctions.text_editor(row7.lunch)
            dinner = utilityFunctions.text_editor(row7.dinner)
            context = {'bf_name': break_fast['Name'],
                       'bf_des': break_fast['Description'],
                       'bf_ing': break_fast['Ingredients'],
                       'bf_steps':break_fast['Steps to cook'],

                      'lunch_name': lunch['Name'],
                       'lunch_des': lunch['Description'],
                       'lunch_ing': lunch['Ingredients'],
                       'lunch_steps':lunch['Steps to cook'],

                       'dinner_name': dinner['Name'],
                       'dinner_des': dinner['Description'],
                       'dinner_ing':dinner['Ingredients'],
                       'dinner_steps':dinner['Steps to cook'],
                       }
            return render(request, 'plan.html', context)
        else:
            break_fast = utilityFunctions.text_editor(row7.break_fast)
            lunch = utilityFunctions.text_editor(row7.lunch)
            dinner = utilityFunctions.text_editor(row7.dinner)
            context = {'bf_name': break_fast['Name'],
                       'bf_des': break_fast['Description'],
                       'bf_ing': break_fast['Ingredients'],
                       'bf_steps': break_fast['Steps to cook'],

                       'lunch_name': lunch['Name'],
                       'lunch_des': lunch['Description'],
                       'lunch_ing': lunch['Ingredients'],
                       'lunch_steps': lunch['Steps to cook'],

                       'dinner_name': dinner['Name'],
                       'dinner_des': dinner['Description'],
                       'dinner_ing': dinner['Ingredients'],
                       'dinner_steps': dinner['Steps to cook'],
                       }
            return render(request, 'plan.html', context)
def ask_gemini(question):
    import google.generativeai as genai
    ic('Entered Gemini')
    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel(model_name = "gemini-2.0-flash-lite")
        response = model.generate_content([question])
        ic(response.text)
        return response.text
    except Exception as e:
        ic(e)

def homepage(request):
    user = request.user
    if User.objects.filter(username=user).exists():
        row = Profile.objects.get(username=user)
        if row.name is None:
            name=user
        else:
            name=row.name.title()
        context={'name':name}
        return render(request, 'home.html',context)
    else:
        return redirect('login')

@login_required
def google_fit_auth(request):
    query_params = urlencode({
        'client_id': GOOGLE_CLIENT_ID,
        'redirect_uri': REDIRECT_URI,
        'response_type': 'code',
        'scope': ' '.join(SCOPES),
        'access_type': 'offline',
        'prompt': 'consent'  # ensures refresh token
    })
    return redirect(f'https://accounts.google.com/o/oauth2/v2/auth?{query_params}')

@login_required
def google_fit_callback(request):
    code = request.GET.get('code')

    token_url = 'https://oauth2.googleapis.com/token'
    data = {
        'code': code,
        'client_id': GOOGLE_CLIENT_ID,
        'client_secret': GOOGLE_CLIENT_SECRET,
        'redirect_uri': REDIRECT_URI,
        'grant_type': 'authorization_code',

    }

    r = requests.post(token_url, data=data)
    token_response = r.json()

    ic(token_response)
    row = GoogleFit.objects.get(username = request.user)
    row.google_fit_access_token = token_response['access_token']
    row.google_fit_refresh_token = token_response.get('refresh_token')
    row.login_time = time.time()
    row.save()

    calorie_data = googlefit.fetch_calories(request.user)
    sleep_data = googlefit.fetch_sleep(request.user)

    row.daily_calorie = calorie_data['daily_calories'][-1]
    row.weekly_calorie = calorie_data['total_calories']
    row.average_calorie = calorie_data['average_calories']
    row.calorie_list = str(calorie_data["daily_calories"])

    row.daily_sleep = sleep_data["daily_sleep_minutes"][-1]
    row.weekly_sleep = sleep_data["total_sleep_minutes"]
    row.average_sleep = sleep_data["average_sleep_minutes"]
    row.sleep_list = str(sleep_data["daily_sleep_minutes"])

    row.save()
    return redirect('profile')

def factors(request):
    context = survey.survey(request)
    if context == 'done':
        return redirect('profile')
    return render(request, "factors.html", context)

def report(request):
    flag = 0 if (time.time() - GoogleFit.objects.get(username=request.user).login_time) > 3600 else 1
    if flag == 0:
        return redirect('profile')
    googlefit.fetch_sleep(request.user)
    caloryFunctions.make_calorie_chart(request.user)
    calorie_plot, sleep_plot, avg_cal, avg_sleep, weight_plot, days= reports.get_report(request.user)
    step_goal = exercise.step_goal(request.user)
    current_steps = googlefit.fetch_step(request.user)
    context = {
        'step_goal': step_goal,
        'current_steps': current_steps,
        'calorie_plot': calorie_plot,
        'sleep_plot': sleep_plot ,
        'average_calorie': avg_cal,
        'average_sleep': avg_sleep,
        'expected_weight': weight_plot,
        'days': days,
        'google_fit': flag,
    }

    return render(request, 'reports.html', context = context)

def contact(request):
    if request.method == "POST":
        name = request.POST['name']
        email = request.POST['email']
        message = request.POST['message']
        ic(name, email, message)
        return render(request, 'contact.html')
    else:
        return render(request, 'contact.html')

def reflect(request):
    context = {'context': googlefit.fetch_step(request.user)}
    return render(request, 'reflect.html', context = context)
