from flask import redirect

from ..forms import ProfileForm,FoodHabitForm, TargetForm, PhysiqueForm, WorkForm
from ..models import Profile, Physique, FoodHabit, Target, Work, Temperature, CalorieChart, GoogleFit, Genetics
from datetime import datetime, timedelta, timezone
from . import caloryFunctions, utilityFunctions, googlefit
from django.http import JsonResponse
import time

def reflect_profile(request):

    user = request.user
    row1 = Profile.objects.get(username=user)  # Profile
    row2 = Physique.objects.get(username=user)  # Physique
    row3 = FoodHabit.objects.get(username=user)  # FoodHabit
    row4 = Target.objects.get(username=user)  # Target
    row5 = Work.objects.get(username=user)  # Target
    row6 = CalorieChart.objects.get(username=user)
    row7 = Temperature.objects.get(username=user)
    row8 = GoogleFit.objects.get(username=user)
    row9 = Genetics.objects.get(username=user)

    temperature = utilityFunctions.get_current_temperature(row7.co_ordinates)
    place = row1.place
    place = place.split(',')
    place = ', '.join(place).title()
    if (time.time() - row8.login_time) > 3600:
        google_fit_connection_status = 0
    else:
        google_fit_connection_status = 1
    row8.google_fit_connection_status = google_fit_connection_status
    row8.save()

    if row9.father_bmi == 0.0 or row9.father_bmi == 0.0 :
        survey_status = 0
    else:
        survey_status = 1
    context = {
                'name': row1.name.title(),
               'dob': row1.dob,
               'age': row1.age,
               'gender': row1.gender,
               'place':place,
               'email': row1.email,
               'mob_number': row1.mob_number,
               'height': row2.height,
               'weight': row2.weight,
               'bmi': row2.bmi,
               'bmi_status': row2.bmi_status.title(),
               'bmr': row2.bmr,
                'stride': row2.stride,
               'food_type': row3.food_type.title(),
               'region': row3.region.title(),
               'start_date': row4.start_date,
               'current_weight': row2.weight,
               'target_weight': row4.target_weight,
               'work': row5.work,
               'intensity': row5.intensity,
               'days_required':row6.days_required,
               'temperature': temperature,
               'img':"https://cdn.dribbble.com/userupload/23707622/file/original-a14b175ba43da197a1b210604f563d3c.gif",
               'google_fit': google_fit_connection_status,
                'hour': datetime.now(timezone(timedelta(hours=5, minutes=30))).hour,
                'survey_status': survey_status,
               }
    return context

def profile_edit(request):
    if request.method == 'POST':
        form1 = ProfileForm(request.POST)
        form2 = PhysiqueForm(request.POST)
        form3 = FoodHabitForm(request.POST)
        form4 = TargetForm(request.POST)
        form5 = WorkForm(request.POST)

        if form1.is_valid() and form2.is_valid() and form3.is_valid() and form4.is_valid() and form5.is_valid():
            user= request.user
            try:
                row1 = Profile.objects.get(username=user)
                row2 = Physique.objects.get(username=user)
                row3 = FoodHabit.objects.get(username=user)
                row4 = Target.objects.get(username=user)
                row5 = Work.objects.get(username=user)
                row7 = Temperature.objects.get(username=user)

                # Update the attributes of the profile
                row1.name = form1.cleaned_data['name'].capitalize()
                row1.dob = form1.cleaned_data['dob']
                row1.mob_number = form1.cleaned_data['mob_number']
                row1.age = datetime.now().year - form1.cleaned_data['dob'].year
                row1.gender = form1.cleaned_data['gender']
                row1.place = form1.cleaned_data['place']
                row1.save()

                row2.height = form2.cleaned_data['height']
                row2.weight = form2.cleaned_data['weight']
                bmi = float(row2.weight) / float(((row2.height / 100) ** 2))
                row2.bmi = bmi
                if bmi < 18.5:
                    row2.bmi_status = 'underweight'
                elif 18.5 <= bmi <= 24.9:
                    row2.bmi_status = 'normal'
                elif 24.9 < bmi <= 29.9:
                    row2.bmi_status = 'overweight'
                elif 29.9< bmi <= 39.9:
                    row2.bmi_status = 'obese'
                else:
                    row2.bmi_status = 'severely obese'
                row2.bmr = utilityFunctions.get_bmr(row2.height, row2.weight, row1.age, row1.gender)
                row2.stride = utilityFunctions.stride_length(height_cm = float(form2.cleaned_data['height']), weight_kg =  float(form2.cleaned_data['weight']), sex = row1.gender, age = row1.age)
                row2.save()

                row3.food_type = form3.cleaned_data['food_type']
                row3.region = form3.cleaned_data['region']
                row3.save()

                row4.start_date = form4.cleaned_data['start_date']
                row4.current_weight = form2.cleaned_data['weight']
                row4.target_weight = form4.cleaned_data['target_weight']
                row4.save()

                row5.work = form5.cleaned_data['work']
                row5.intensity = form5.cleaned_data['intensity']
                caloric = 0

                if form5.cleaned_data['work'] == 'Nothing':
                    caloric = 1200

                elif form5.cleaned_data['work'] == 'Household works':
                    if form5.cleaned_data['intensity'] == 1:
                        caloric = 2180
                    elif form5.cleaned_data['intensity'] == 2:
                        caloric = 2360
                    elif form5.cleaned_data['intensity'] == 3:
                        caloric = 2540
                    elif form5.cleaned_data['intensity'] == 4:
                        caloric = 2720
                    elif form5.cleaned_data['intensity'] == 5:
                        caloric = 2900

                elif form5.cleaned_data['work'] == 'Office work':
                    if form5.cleaned_data['intensity'] == 1:
                        caloric = 1640
                    elif form5.cleaned_data['intensity'] == 2:
                        caloric = 1855
                    elif form5.cleaned_data['intensity'] == 3:
                        caloric = 2070
                    elif form5.cleaned_data['intensity'] == 4:
                        caloric = 2285
                    elif form5.cleaned_data['intensity'] == 5:
                        caloric = 2500

                elif form5.cleaned_data['work'] == 'Sports Exercises':
                    if form5.cleaned_data['intensity'] == 1:
                        caloric = 2510
                    elif form5.cleaned_data['intensity'] == 2:
                        caloric = 2877.5
                    elif form5.cleaned_data['intensity'] == 3:
                        caloric = 3245
                    elif form5.cleaned_data['intensity'] == 4:
                        caloric = 3612.5
                    elif form5.cleaned_data['intensity'] == 5:
                        caloric = 3980

                elif form5.cleaned_data['work'] == 'GYM trainings':
                    if form5.cleaned_data['intensity'] == 1:
                        caloric = 2210
                    elif form5.cleaned_data['intensity'] == 2:
                        caloric = 2582.5
                    elif form5.cleaned_data['intensity'] == 3:
                        caloric = 2955
                    elif form5.cleaned_data['intensity'] == 4:
                        caloric = 3327.5
                    elif form5.cleaned_data['intensity'] == 5:
                        caloric = 3700

                row5.work_calorie = caloric
                row5.save()

                ls = row1.place.split(',')
                print('Temperature is being edited')
                row7.city = ls[0]
                print(ls)
                row7.state = ls[1]
                co_ordinates = utilityFunctions.get_location(ls[0].lower())
                row7.co_ordinates = co_ordinates
                row7.current_temperature = utilityFunctions.get_current_temperature(co_ordinates)
                row7.avg_temperature = utilityFunctions.get_avg_temperature(co_ordinates)
                row7.save()

                print("Profile updated successfully!")
                return 'done'
            except Exception as e:
                print(f"An error occurred: {e}")
        else:
            if not form1.is_valid():
                print("Form1 is not valid", form1.errors)
            if not form2.is_valid():
                print("Form2 is not valid", form2.errors)
            if not form3.is_valid():
                print("Form3 is not valid", form3.errors)
            if not form4.is_valid():
                print("Form4 is not valid", form4.errors)
            if not form5.is_valid():
                print("Form5 is not valid", form5.errors)
    else:
        form1 = ProfileForm()
        form2 = PhysiqueForm()
        form3 = FoodHabitForm()
        form4 = TargetForm()
        form5 = WorkForm()
    user = request.user
    row1 = Profile.objects.get(username=user)
    context = {'form1': form1, 'form2': form2, 'form3': form3, 'form4': form4, 'form5': form5, 'username':row1.name.title()}
    return context