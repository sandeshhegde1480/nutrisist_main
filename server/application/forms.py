from django.contrib.auth.forms import UserCreationForm
from django import forms
from django.contrib.auth.models import User
from .models import Profile, Physique, Target, FoodHabit, Work, Genetics
class CreateUserForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']
class ProfileForm(forms.ModelForm):
    dob = forms.DateField(
        widget=forms.DateInput(attrs={'type': 'date'}),  # Uses HTML5 date input
        input_formats=['%d/%m/%Y']  # Optional, if you want to specify input formats
    )

    class Meta:
        model = Profile
        fields = ['name', 'dob', 'mob_number', 'gender', 'place']
class PhysiqueForm(forms.ModelForm):
    class Meta:
        model = Physique
        fields=['height', 'weight']
class FoodHabitForm(forms.ModelForm):
    class Meta:
        model = FoodHabit
        fields = ['food_type', 'region']
class TargetForm(forms.ModelForm):
    start_date = forms.DateField(
        widget=forms.DateInput(attrs={'type': 'date'}),  # Uses HTML5 date input
        input_formats=['%d/%m/%Y'])
    class Meta:
        model = Target
        fields = ['start_date', 'target_weight']
class WorkForm(forms.ModelForm):
    class Meta:
        model = Work
        fields = ['work', 'intensity']
class GeneticForm(forms.Form):
    father_height = forms.FloatField(initial=0.00)
    father_weight = forms.FloatField(initial=0.00)
    father_age = forms.FloatField(initial=0.00)
    mother_age = forms.FloatField(initial=0.00)
    mother_height = forms.FloatField(initial=0.00)
    mother_weight = forms.FloatField(initial=0.00)

    # Choices
    q1_choice = [(1, 'Underweight'), (2, 'Overweight or Obesity'), (3, 'No known issues'), (4, 'Not sure')]
    q2_choice = [(1, 'Yes, very similar'), (2, 'Somewhat similar'), (3, 'No, very different'),
                 (4, "I don’t have siblings"), (5, 'Not sure')]
    q3_choice = [(1, 'Yes'), (2, 'No'), (3, 'Not sure')]
    q4_choice = [(1, "Yes, I gained easily"), (2, "Yes, I lost easily"),
                 (3, "No, it stayed consistent"), (4, "I don’t remember")]
    q5_choice = [(1, 'Strongly agree'), (2, 'Agree'), (3, 'Neutral'), (4, 'Disagree'), (5, 'Strongly disagree')]
    q6_choice = [(1, 'I gain more easily'), (2, 'I lose more easily'),
                 (3, "I’m about the same as others"), (4, 'Not sure')]

    # Form fields for the questions (using initial instead of default)
    q1 = forms.ChoiceField(choices=q1_choice, label="Have either of your biological parents ever struggled with weight issues?", initial=3)
    q2 = forms.ChoiceField(choices=q2_choice, label="Do any of your siblings have similar body type or weight patterns as you?" , initial=3)
    q3 = forms.ChoiceField(choices=q3_choice, label="Have other close family members experienced notable weight issues?", initial=2)
    q4 = forms.ChoiceField(choices=q4_choice, label="Growing up, did your weight change without major lifestyle changes?", initial=3)
    q5 = forms.ChoiceField(choices=q5_choice, label="Do you feel your current weight is mostly influenced by your genetics?", initial=3)
    q6 = forms.ChoiceField(choices=q6_choice, label="Compared to peers, do you gain or lose weight more easily?", initial=3)

class ContactForm(forms.Form):
    name = forms.CharField()
    email = forms.EmailField()
    message = forms.CharField()