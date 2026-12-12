from flask import Flask, render_template_string, request, redirect, url_for
from datetime import datetime

app = Flask(__name__)

# داده‌ها در حافظه (برای تست)
attendance_records = {}
grades_records = {}

# ---------- قالب‌های HTML ----------
base_html = """
<!DOCTYPE html>
<html lang="fa">
<head>
    <meta charset="UTF-8">
    <title>{{ title }}</title>
    <style>
        body {
            font-family: Vazirmatn, Tahoma, sans-serif;
            direction: rtl;
            background: #f8f9fa;
            margin: 0;
            padding: 0;
        }
        .container {
            width: 90%;
            max-width: 800px;
            margin: 40px auto;
            background: white;
            border-radius: 12px;
            box-shadow: 0 0 10px rgba(0,0,0,0.1);
            padding: 30px;
        }
        h1 {
            color: #333;
            text-align: center;
        }
        form {
            display: flex;
            flex-direction: column;
            gap: 10px;
        }
        input, select, button {
            padding: 10px;
            font-size: 16px;
            border-radius: 8px;
            border: 1px solid #ccc;
        }
        button {
            background-color: #007bff;
            color: white;
            cursor: pointer;
            transition: 0.2s;
        }
        button:hover {
            background-color: #0056b3;
        }
        a {
            text-decoration: none;
            color: #007bff;
        }
        a:hover {
            text-decoration: underline;
        }
        table {
            width: 100%;
            border-collapse: collapse;
            margin-top: 15px;
        }
        th, td {
            border: 1px solid #ccc;
            padding: 8px 10px;
            text-align: center;
        }
        th {
            background-color: #007bff;
            color: white;
        }
        .menu {
            text-align: center;
            margin-top: 20px;
        }
    </style>
</head>
<body>
<div class="container">
    {% block content %}{% endblock %}
    <div class="menu">
        <hr>
        <a href="/">🏠 صفحه اصلی</a> |
        <a href="/register">📝 ثبت حضور/نمره</a> |
        <a href="/view">👨‍🎓 مشاهده وضعیت دانشجو</a>
    </div>
</div>
</body>
</html>
"""

# ---------- صفحه اصلی ----------
@app.route('/')
def home():
    return render_template_string(base_html + """
    {% block content %}
        <h1>سیستم ثبت حضور و نمره دانشجویان</h1>
        <p style="text-align:center;">به سامانه حضور و غیاب و ثبت نمره خوش آمدید.</p>
    {% endblock %}
    """, title="صفحه اصلی")

# ---------- ثبت حضور یا نمره ----------
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        student_id = request.form['student_id']
        record_type = request.form['type']
        date = request.form['date']
        value = request.form['value']

        if record_type == 'attendance':
            attendance_records.setdefault(student_id, []).append({
                'date': date,
                'status': value
            })
        else:
            grades_records.setdefault(student_id, []).append({
                'date': date,
                'grade': value
            })

        return redirect(url_for('register'))

    return render_template_string(base_html + """
    {% block content %}
        <h1>📝 ثبت حضور یا نمره</h1>
        <form method="post">
            <input type="text" name="student_id" placeholder="شماره دانشجویی" required>
            <select name="type">
                <option value="attendance">ثبت حضور</option>
                <option value="grade">ثبت نمره</option>
            </select>
            <input type="text" name="date" placeholder="تاریخ (مثلاً 1403/07/10)" required>
            <input type="text" name="value" placeholder="وضعیت حضور یا نمره" required>
            <button type="submit">ثبت اطلاعات</button>
        </form>
    {% endblock %}
    """, title="ثبت اطلاعات")

# ---------- مشاهده حضور و نمره ----------
@app.route('/view', methods=['GET', 'POST'])
def view():
    student_data = None
    student_id = None

    if request.method == 'POST':
        student_id = request.form['student_id']
        attendance = attendance_records.get(student_id, [])
        grades = grades_records.get(student_id, [])
        student_data = {'attendance': attendance, 'grades': grades}

    return render_template_string(base_html + """
    {% block content %}
        <h1>👨‍🎓 مشاهده وضعیت دانشجو</h1>
        <form method="post">
            <input type="text" name="student_id" placeholder="شماره دانشجویی را وارد کنید" required>
            <button type="submit">نمایش</button>
        </form>

        {% if student_data %}
            <h3>📅 سوابق حضور</h3>
            {% if student_data.attendance %}
                <table>
                    <tr><th>تاریخ</th><th>وضعیت</th></tr>
                    {% for r in student_data.attendance %}
                        <tr><td>{{ r.date }}</td><td>{{ r.status }}</td></tr>
                    {% endfor %}
                </table>
            {% else %}
                <p>🔹 هیچ حضور ثبت نشده است.</p>
            {% endif %}

            <h3>📘 نمرات امتحان</h3>
            {% if student_data.grades %}
                <table>
                    <tr><th>تاریخ</th><th>نمره</th></tr>
                    {% for r in student_data.grades %}
                        <tr><td>{{ r.date }}</td><td>{{ r.grade }}</td></tr>
                    {% endfor %}
                </table>
            {% else %}
                <p>🔹 نمره‌ای ثبت نشده است.</p>
            {% endif %}
        {% endif %}
    {% endblock %}
    """, title="مشاهده وضعیت دانشجو", student_data=student_data)

# ---------- اجرای برنامه ----------
if __name__ == '__main__':
    app.run(debug=True)
