from ..models import Profile, Physique, FoodHabit, Target, DietMemory, Work, CalorieChart, GoogleFit
from . import utilityFunctions
import ast
from plotly.offline import plot
import plotly.graph_objs as go

from icecream import ic


def create_plot(x, y, yaxis_title,color='orange', ):
    trace1 = go.Scatter(
        x=x,
        y=y,
        mode='lines+markers',  # Show both lines and markers (points)
        name='Daily',
        marker=dict(color=color, size=8),
        line=dict(width=2),
        hoverinfo='x+y',  # Ensure hover displays both x and y values
    )
    layout = go.Layout(
        yaxis=dict(title=yaxis_title, showgrid=True),
        width=420,
        height=200,
        plot_bgcolor='white',
        paper_bgcolor='white',
        font=dict(family='Arial', size=14),
        margin=dict(l=40, r=40, t=50, b=40),
        hovermode='closest',  # Ensures the hover is triggered on the closest point
        hoverlabel=dict(
            bgcolor='white',
            font=dict(size=12, color='black'),
            bordercolor='black'
        )
    )

    fig = go.Figure(data=[trace1], layout=layout)
    return plot(fig, output_type='div', include_plotlyjs=True, config={
        'displayModeBar': False
    })

def create_bar_plot(x, y, yaxis_title, color='purple'):
    trace = go.Bar(
        x=x,
        y=y,
        marker=dict(color=color),
        hoverinfo='x+y'
    )

    layout = go.Layout(
        yaxis=dict(title=yaxis_title, showgrid=True),
        width=420,
        height=200,
        plot_bgcolor='white',
        paper_bgcolor='white',
        font=dict(family='Arial', size=14),
        margin=dict(l=40, r=40, t=50, b=40),
        hovermode='closest',
        hoverlabel=dict(
            bgcolor='white',
            font=dict(size=12, color='black'),
            bordercolor='black'
        )
    )

    fig = go.Figure(data=[trace], layout=layout)
    return plot(fig, output_type='div', include_plotlyjs=True, config={
        'displayModeBar': False
    })

def get_report(username):
    # Fetch user data
    row2 = Physique.objects.get(username=username)
    row4 = Target.objects.get(username=username)
    row5 = Work.objects.get(username=username)
    row7 = CalorieChart.objects.get(username=username)
    row = GoogleFit.objects.get(username=username)

    # Prepare x-axis data (week tracking)
    x = utilityFunctions.week_track()

    # Generate Calorie Plot
    calorie_data = ast.literal_eval(row.calorie_list) if row.calorie_list else [0] * 7  # Default to 0s if no data
    calorie = []
    for i in calorie_data:
        calorie.append((i+float(row5.work_calorie) + float(row2.bmr))/3)
    calorie_plot = create_plot(x, calorie, yaxis_title='Kcal/day')

    # Generate Sleep Plot
    sleep_data = ast.literal_eval(row.sleep_list) if row.sleep_list else [0] * 7  # Default to 0s if no data
    sleep_plot = create_bar_plot(x, sleep_data, yaxis_title='Sleep-time(minutes)')
    days = 0

    #Weight expectation weight
    week = ['0']
    weight = [float(row4.current_weight)]
    if row7.intention == 'weight_gain':
        days = (abs(float(row4.target_weight) - float(row4.current_weight)))//0.1
        i = 0
        count = 0
        while i <= days + 7:
            i += 7
            count += 1
            week.append(f'{count} w')
            weight.append(weight[-1] + (7 * 0.1))

    if row7.intention == 'weight_loss':
        days = (abs(float(row4.current_weight)-float(row4.target_weight) ))//0.14
        i = 0
        count = 0
        while i <= days + 7:
            i += 7
            count+=1
            week.append(f'{count} w')
            weight.append(weight[-1] + (7 * 0.14))
    weight_plot = create_plot(week, weight, yaxis_title='Kilogram', color='purple')
    avg_cal = round(sum(calorie[0:-1])/(len(calorie)-1), 2)
    return calorie_plot, sleep_plot, avg_cal, row.average_sleep, weight_plot, days