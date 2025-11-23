from ..models import Genetics, Physique
from ..forms import GeneticForm

def survey(request):
    if request.method == 'POST':
        form1 = GeneticForm(request.POST)
        if form1.is_valid():
            user = request.user
            row1 = Genetics.objects.get(username = user)
            try:
                #logic
                print('-------------------------------- Genetics ----------------------------------')
                row1.father_age = form1.cleaned_data['father_age']
                row1.mother_age = form1.cleaned_data['mother_age']
                father_height = form1.cleaned_data['father_height']
                father_weight = form1.cleaned_data['father_weight']
                mother_height = form1.cleaned_data['mother_height']
                mother_weight = form1.cleaned_data['mother_weight']
                father_bmi = father_weight/((father_height/100)**2)
                mother_bmi = mother_weight / ((mother_height / 100) ** 2)
                row1.status = Physique.objects.get(username = user).bmi_status
                physique = Physique.objects.get(username=user)
                bmi = physique.bmi

                q1 = form1.cleaned_data.get('q1')  # Parents' weight issues
                q2 = form1.cleaned_data.get('q2')  # Sibling similarity
                q3 = form1.cleaned_data.get('q3')  # Other relatives
                q4 = form1.cleaned_data.get('q4')  # Childhood trend
                q5 = form1.cleaned_data.get('q5')  # Belief in genetics
                q6 = form1.cleaned_data.get('q6')  # Peer comparison
                points = 0
                conclusion = 'no'

                if bmi > 24.9:
                    if father_bmi > 24.9 and mother_bmi > 24.9:
                        points += 2
                    elif father_bmi > 24.9 or mother_bmi > 24.9:
                        points += 1

                    if q1 == '2':
                        points += 1
                    if q2 in ['1', '2']:
                        points += 1
                    if q3 == '1':
                        points += 1
                    if q4 in ['1', '3']:
                        points += 1
                    if q5 in ['1', '2', '3']:
                        points += 1
                    if q6 == '1':
                        points += 1

                elif bmi < 18.5:
                    if father_bmi < 18.5 and mother_bmi < 18.5:
                        points += 2
                    elif father_bmi< 18.5 or mother_bmi < 18.5:
                        points += 1

                    if q1 == '1':  # Parents underweight
                        points += 1
                    if q2 in ['1', '2']:  # Siblings also underweight or normal
                        points += 1
                    if q3 == '1':  # Other relatives underweight
                        points += 1
                    if q4 in ['2', '3']:  # Lost weight easily or stayed consistent
                        points += 1
                    if q5 in ['1', '2', '3']:  # Believes genetics play a role
                        points += 1
                    if q6 == '2':  # Loses weight more easily than peers
                        points += 1
                else:
                    pass

                if points >= 4:
                    conclusion = 'yes'
                if points in [2,3]:
                    conclusion = 'possible'
                if points<2:
                    conclusion = 'no'
                row1.father_bmi = father_bmi
                row1.mother_bmi = mother_bmi
                row1.genetic_score = points
                row1.conclusion = conclusion
                row1.save()
                return 'done'
            except Exception as e:
                print(e)
        else:
            if not form1.is_valid():
                print("Form1 is not valid", form1.errors)
    else:
        form1 = GeneticForm()
    context = {'form1': form1}
    return context