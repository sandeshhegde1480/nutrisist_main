from ..models import Profile, Physique, FoodHabit, Target, DietMemory, Work, CalorieChart, GoogleFit
import math

def make_calorie_chart(username):
   try:
       row2 = Physique.objects.get(username = username)
       row4 = Target.objects.get(username=username)
       row5 = Work.objects.get(username=username)
       row7 = CalorieChart.objects.get(username=username)
       row8 = GoogleFit.objects.get(username=username)
       calorie_burnt= (row5.work_calorie+row2.bmr)/2
       print(row5.work_calorie,'-------------------------', row2.bmr)
       if row8.average_calorie > 0:
           calorie_burnt = (row5.work_calorie + row2.bmr + row8.average_calorie) / 3
       row7.calorie_burnt = calorie_burnt
       print(calorie_burnt)
       row7.save()

       if row4.target_weight > row4.current_weight:
           row7.intention = 'weight_gain'
           row7.save()
       else:
           row7.intention = 'weight_loss'
           row7.save()
       fac = abs(float(row4.target_weight) - float(row4.current_weight))
       row7.factor = fac
       row7.save()
       if row7.intention == 'weight_gain':
           row7.days_required = fac / 0.1
           breakfast = row7.breakfast = (35 * (row7.calorie_burnt+ 700)) / 100
           lunch = row7.lunch = (40 * (row7.calorie_burnt + 700)) / 100
           dinner = row7.dinner = (25 * (row7.calorie_burnt + 700)) / 100
           row7.calorie_intake = breakfast + lunch + dinner
           row7.save()
       elif row7.intention == 'weight_loss':
           row7.days_required = math.ceil(fac / 0.14)
           breakfast = row7.breakfast = (35 * (row7.calorie_burnt - 1000)) / 100
           lunch = row7.lunch = (40 * (row7.calorie_burnt - 1000)) / 100
           dinner = row7.dinner = (25 * (row7.calorie_burnt - 1000)) / 100
           row7.calorie_intake = breakfast + lunch + dinner
           row7.save()
       print(row7.calorie_burnt)
       print(row7.calorie_intake)

   except Exception as e:
       print(e)

def temperature_factor(username):
    pass