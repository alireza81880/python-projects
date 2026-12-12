import pygal
from IPython.display import display,SVG

bar_chart = pygal.Bar()


bar_chart.add('Python', [10, 20, 30, 40, 50])
bar_chart.add('Java', [15, 25, 35, 45, 55])


bar_chart.title = 'ss'


bar_chart.render_to_file('bar_chart.svg')
display(SVG('bar_chart.svg'))