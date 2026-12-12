from flask import Flask, render_template, request, redirect, url_for, session
from flask_sqlalchemy import SQLAlchemy
import jdatetime
from datetime import datetime
import os

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:////home/alireza81880g/attendance.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = 'your-secret-key-here'
db = SQLAlchemy(app)

# مدل دیتابیس
class Presence(db.Model):
    __tablename__ = 'presence'
    id = db.Column(db.Integer, primary_key=True)
    student_code = db.Column(db.String(20))
    date = db.Column(db.String(20))
    class_type = db.Column(db.String(20))
    class_name = db.Column(db.String(50))
    timestamp = db.Column(db.String(20))

# تابع برای ایجاد دیتابیس
def init_db():
    with app.app_context():
        db.create_all()


# اطلاعات لاگین استاد
TEACHER_CREDENTIALS = {
    "teacher_code": "nimasalehi",
    "password": "assembly404"
}


# توابع کمکی
def get_persian_date():
    now = datetime.now()
    persian_date = jdatetime.datetime.fromgregorian(
        year=now.year,
        month=now.month,
        day=now.day
    )
    return persian_date.strftime('%Y/%m/%d')

def validate_persian_date(date_str):
    # بررسی صحت تاریخ شمسی
    try:
        if len(date_str) != 10 or date_str[4] != '/' or date_str[7] != '/':
            return None

        year = int(date_str[:4])
        month = int(date_str[5:7])
        day = int(date_str[8:10])

        # ایجاد تاریخ برای validation
        test_date = jdatetime.datetime(year, month, day)
        return date_str
    except:
        return None

# صفحه اصلی
@app.route('/')
def index():
    init_db()  # مطمئن می‌شویم دیتابیس وجود دارد
    today_date = get_persian_date()

    return f'''
    <!DOCTYPE html>
    <html dir="rtl">
    <head>
        <meta charset="UTF-8">
        <title>سیستم حضور غیاب</title>
        <style>
            body {{ font-family: Tahoma; text-align: center; padding: 20px; }}
            .section {{ border: 2px solid #4CAF50; padding: 20px; margin: 10px; border-radius: 10px; }}
            input, select {{ padding: 8px; margin: 5px; width: 200px; }}
            button {{ padding: 10px 20px; background: #4CAF50; color: white; border: none; border-radius: 5px; cursor: pointer; }}
            button:hover {{ background: #45a049; }}
            .teacher-btn {{ background: #2196F3; }}
            .logout-btn {{ background: #f44336; }}
            .success {{ color: green; }}
            .error {{ color: red; }}
        </style>
    </head>
    <body>
        <h1>🎓 سیستم حضور غیاب</h1>
        <p>امروز: <strong>{today_date}</strong></p>

        <div class="section">
            <h2>👨‍🏫 بخش استاد</h2>
            <a href="/teacher_login" class="teacher-btn" style="padding: 10px 20px; color: white; text-decoration: none; border-radius: 5px;">
                ورود به پنل استاد
            </a>
        </div>

        <div class="section">
            <h2>👨‍🎓 بخش دانشجو</h2>
            <form action="/view_attendance" method="POST">
                <input type="text" name="student_code" placeholder="شماره دانشجویی" required><br>
                <button type="submit">👀 مشاهده حضورغیاب من</button>
            </form>
        </div>
    </body>
    </html>
    '''

# لاگین استاد
@app.route('/teacher_login', methods=['GET', 'POST'])
def teacher_login():
    if request.method == 'POST':
        teacher_code = request.form['teacher_code']
        password = request.form['password']

        if teacher_code == TEACHER_CREDENTIALS["teacher_code"] and password == TEACHER_CREDENTIALS["password"]:
            session['teacher_logged_in'] = True
            return redirect('/teacher')
        else:
            return '''
            <div dir="rtl" style="text-align: center; padding: 50px;">
                <h2 class="error">خطا در ورود</h2>
                <p>کد استاد یا رمز عبور اشتباه است</p>
                <a href="/teacher_login">تلاش مجدد</a>
            </div>
            '''

    return '''
    <!DOCTYPE html>
    <html dir="rtl">
    <head>
        <meta charset="UTF-8">
        <title>ورود استاد</title>
        <style>
            body {{ font-family: Tahoma; text-align: center; padding: 50px; }}
            input {{ padding: 8px; margin: 5px; width: 200px; }}
            button {{ padding: 10px 20px; background: #2196F3; color: white; border: none; border-radius: 5px; }}
        </style>
    </head>
    <body>
        <h2>ورود به پنل استاد</h2>
        <form method="POST">
            <input type="text" name="teacher_code" placeholder="کد استاد" required><br>
            <input type="password" name="password" placeholder="رمز عبور" required><br>
            <button type="submit">ورود</button>
        </form>
        <br>
        <p>کد استاد: <strong>12345</strong> | رمز: <strong>admin123</strong></p>
        <a href="/">بازگشت به صفحه اصلی</a>
    </body>
    </html>
    '''

# پنل استاد
@app.route('/teacher')
def teacher_page():
    if not session.get('teacher_logged_in'):
        return redirect('/teacher_login')

    today_date = get_persian_date()

    return f'''
    <!DOCTYPE html>
    <html dir="rtl">
    <head>
        <meta charset="UTF-8">
        <title>پنل استاد</title>
        <style>
            body {{ font-family: Tahoma; padding: 20px; }}
            .form-section {{ background: #f0f8ff; padding: 20px; margin: 10px; border-radius: 10px; }}
            input, select {{ padding: 8px; margin: 5px; width: 250px; }}
            button {{ padding: 10px 20px; margin: 5px; color: white; border: none; border-radius: 5px; cursor: pointer; }}
            .submit-btn {{ background: #4CAF50; }}
            .logout-btn {{ background: #f44336; }}
            .info {{ background: #ffeb3b; color: #000; padding: 10px; border-radius: 5px; margin: 10px 0; }}
        </style>
    </head>
    <body>
        <h2>👨‍🏫 پنل استاد</h2>
        <p>امروز: <strong>{today_date}</strong></p>

        <div class="info">
            💡 <strong>توجه:</strong> دانشجو می‌تواند در هر دو کلاس در یک روز شرکت کند
        </div>

        <div class="form-section">
            <h3>📝 ثبت حضور غیاب</h3>
            <form action="/mark_attendance" method="POST">
                <input type="text" name="student_code" placeholder="شماره دانشجویی" required><br>
                <input type="text" name="class_name" placeholder="نام درس (مثال: ساختار)" required><br>
                <select name="class_type" required>
                    <option value="">انتخاب کلاس</option>
                    <option value="کلاس اول">کلاس اول</option>
                    <option value="کلاس دوم">کلاس دوم</option>
                    <option value="هردو کلاس">هردو کلاس</option>
                </select><br>
                <input type="text" name="manual_date" placeholder="تاریخ شمسی (مثال: 1404/08/01)" value="{today_date}">
                <small>فرمت: سال/ماه/روز - می‌توانید تاریخ را تغییر دهید</small><br>
                <button type="submit" class="submit-btn">✅ ثبت حضور</button>
            </form>
        </div>

        <div class="form-section">
            <h3>📊 گزارش‌ها</h3>
            <a href="/all_attendance" style="padding: 10px 20px; background: #2196F3; color: white; text-decoration: none; border-radius: 5px; margin: 5px;">
                مشاهده همه حضورغیاب‌ها
            </a>
            <a href="/search_attendance" style="padding: 10px 20px; background: #9C27B0; color: white; text-decoration: none; border-radius: 5px; margin: 5px;">
                جستجوی پیشرفته
            </a>
            <a href="/teacher_logout" class="logout-btn" style="padding: 10px 20px; color: white; text-decoration: none; border-radius: 5px; margin: 5px;">
                خروج
            </a>
        </div>
    </body>
    </html>
    '''

# ثبت حضور
@app.route('/mark_attendance', methods=['POST'])
def mark_attendance():
    if not session.get('teacher_logged_in'):
        return redirect('/teacher_login')

    student_code = request.form['student_code']
    class_name = request.form['class_name']
    class_type = request.form['class_type']
    manual_date = request.form['manual_date'].strip()

    # بررسی تاریخ
    if manual_date:
        persian_date = validate_persian_date(manual_date)
        if not persian_date:
            return '''
            <div dir="rtl" style="text-align: center; padding: 50px;">
                <h2 class="error">خطا در تاریخ</h2>
                <p>تاریخ وارد شده معتبر نیست. لطفاً تاریخ را به فرمت YYYY/MM/DD وارد کنید.</p>
                <a href="/teacher">بازگشت به پنل استاد</a>
            </div>
            '''
    else:
        persian_date = get_persian_date()

    miladi_date = datetime.now().strftime('%Y-%m-%d')

    success_messages = []

    # اگر "هردو کلاس" انتخاب شده باشد
    if class_type == "هردو کلاس":
        classes_to_mark = ["کلاس اول", "کلاس دوم"]
    else:
        classes_to_mark = [class_type]

    for cls in classes_to_mark:
        # چک کردن تکراری نبودن - فقط برای کلاس و تاریخ خاص
        existing = Presence.query.filter_by(
            student_code=student_code,
            date=persian_date,
            class_type=cls,
            class_name=class_name
        ).first()

        if not existing:
            new_presence = Presence(
                student_code=student_code,
                date=persian_date,
                class_type=cls,
                class_name=class_name,
                timestamp=miladi_date
            )
            db.session.add(new_presence)
            success_messages.append(f"کلاس {cls}")

    if success_messages:
        db.session.commit()
        classes_str = " و ".join(success_messages)
        return f'''
        <div dir="rtl" style="text-align: center; padding: 50px;">
            <h2 class="success">✅ ثبت موفق</h2>
            <p>حضور دانشجوی <strong>{student_code}</strong> با موفقیت ثبت شد</p>
            <p>📅 تاریخ: {persian_date}</p>
            <p>🏫 کلاس‌ها: {classes_str}</p>
            <p>🎯 درس: {class_name}</p>
            <br>
            <a href="/teacher">ثبت حضور دیگر</a> |
            <a href="/">صفحه اصلی</a>
        </div>
        '''
    else:
        return f'''
        <div dir="rtl" style="text-align: center; padding: 50px;">
            <h2 class="error">⚠️ خطا</h2>
            <p>این دانشجو در تاریخ <strong>{persian_date}</strong> برای درس <strong>{class_name}</strong> قبلاً در کلاس‌های انتخاب شده ثبت شده است</p>
            <br>
            <a href="/teacher">بازگشت به پنل استاد</a>
        </div>
        '''

# مشاهده همه حضورغیاب‌ها
@app.route('/all_attendance')
def all_attendance():
    if not session.get('teacher_logged_in'):
        return redirect('/teacher_login')

    records = Presence.query.order_by(Presence.timestamp.desc()).all()

    result = '''
    <!DOCTYPE html>
    <html dir="rtl">
    <head>
        <meta charset="UTF-8">
        <title>همه حضورغیاب‌ها</title>
        <style>
            body { font-family: Tahoma; padding: 20px; }
            .record { background: #f0f0f0; padding: 10px; margin: 5px; border-radius: 5px; }
            .class1 { border-right: 5px solid #4CAF50; }
            .class2 { border-right: 5px solid #2196F3; }
            .both { border-right: 5px solid #FF9800; }
        </style>
    </head>
    <body>
        <h2>📊 همه حضورغیاب‌ها</h2>
        <a href="/teacher">بازگشت به پنل استاد</a><br><br>
    '''

    for record in records:
        if record.class_type == "کلاس اول":
            class_color = 'class1'
        elif record.class_type == "کلاس دوم":
            class_color = 'class2'
        else:
            class_color = 'both'

        result += f'''
        <div class="record {class_color}">
            🆔 <strong>{record.student_code}</strong> |
            📅 {record.date} |
            🏫 {record.class_type} |
            🎯 {record.class_name}
        </div>
        '''

    result += '</body></html>'
    return result

# جستجوی پیشرفته
@app.route('/search_attendance')
def search_attendance():
    if not session.get('teacher_logged_in'):
        return redirect('/teacher_login')

    return '''
    <!DOCTYPE html>
    <html dir="rtl">
    <head>
        <meta charset="UTF-8">
        <title>جستجوی پیشرفته</title>
        <style>
            body { font-family: Tahoma; padding: 20px; }
            input, select { padding: 8px; margin: 5px; width: 250px; }
            button { padding: 10px 20px; background: #2196F3; color: white; border: none; border-radius: 5px; }
        </style>
    </head>
    <body>
        <h2>🔍 جستجوی پیشرفته</h2>
        <form action="/search_results" method="POST">
            <input type="text" name="student_code" placeholder="شماره دانشجویی (اختیاری)"><br>
            <input type="text" name="date" placeholder="تاریخ شمسی (اختیاری)"><br>
            <select name="class_type">
                <option value="">همه کلاس‌ها</option>
                <option value="کلاس اول">کلاس اول</option>
                <option value="کلاس دوم">کلاس دوم</option>
                <option value="هردو کلاس">هردو کلاس</option>
            </select><br>
            <button type="submit">جستجو</button>
        </form>
        <br>
        <a href="/teacher">بازگشت به پنل استاد</a>
    </body>
    </html>
    '''

# نتایج جستجو
@app.route('/search_results', methods=['POST'])
def search_results():
    if not session.get('teacher_logged_in'):
        return redirect('/teacher_login')

    student_code = request.form['student_code']
    date = request.form['date']
    class_type = request.form['class_type']

    # ساخت query داینامیک
    query = Presence.query

    if student_code:
        query = query.filter(Presence.student_code == student_code)
    if date:
        query = query.filter(Presence.date == date)
    if class_type:
        query = query.filter(Presence.class_type == class_type)

    records = query.order_by(Presence.timestamp.desc()).all()

    result = '''
    <!DOCTYPE html>
    <html dir="rtl">
    <head>
        <meta charset="UTF-8">
        <title>نتایج جستجو</title>
        <style>
            body { font-family: Tahoma; padding: 20px; }
            .record { background: #f0f0f0; padding: 10px; margin: 5px; border-radius: 5px; }
            .class1 { border-right: 5px solid #4CAF50; }
            .class2 { border-right: 5px solid #2196F3; }
        </style>
    </head>
    <body>
        <h2>نتایج جستجو</h2>
        <a href="/search_attendance">جستجوی مجدد</a> |
        <a href="/teacher">پنل استاد</a><br><br>
    '''

    if records:
        for record in records:
            class_color = 'class1' if record.class_type == 'کلاس اول' else 'class2'
            result += f'''
            <div class="record {class_color}">
                🆔 <strong>{record.student_code}</strong> |
                📅 {record.date} |
                🏫 {record.class_type} |
                🎯 {record.class_name}
            </div>
            '''
    else:
        result += '<p>هیچ رکوردی یافت نشد</p>'

    result += '</body></html>'
    return result

# مشاهده حضورغیاب دانشجو
@app.route('/view_attendance', methods=['POST'])
def view_attendance():
    student_code = request.form['student_code']
    records = Presence.query.filter_by(student_code=student_code).order_by(Presence.timestamp.desc()).all()

    if records:
        result = f'''
        <!DOCTYPE html>
        <html dir="rtl">
        <head>
            <meta charset="UTF-8">
            <title>حضورغیاب دانشجو</title>
            <style>
                body {{ font-family: Tahoma; padding: 20px; }}
                .record {{ background: #e8f5e9; padding: 10px; margin: 5px; border-radius: 5px; }}
                .class1 {{ border-right: 5px solid #4CAF50; }}
                .class2 {{ border-right: 5px solid #2196F3; }}
            </style>
        </head>
        <body>
            <h2>👨‍🎓 تاریخ‌های حضور دانشجو {student_code}</h2>
            <a href="/">بازگشت</a><br><br>
        '''
        for record in records:
            class_color = 'class1' if record.class_type == 'کلاس اول' else 'class2'
            result += f'<div class="record {class_color}">📅 {record.date} - 🏫 {record.class_type} - 🎯 {record.class_name}</div>'

        result += '</body></html>'
        return result
    else:
        return f'''
        <div dir="rtl" style="text-align: center; padding: 50px;">
            <h2>⚠️ خطا</h2>
            <p>هیچ رکوردی برای شماره دانشجویی <strong>{student_code}</strong> یافت نشد</p>
            <br>
            <a href="/">بازگشت به صفحه اصلی</a>
        </div>
        '''

# لاگ اوت استاد
@app.route('/teacher_logout')
def teacher_logout():
    session.pop('teacher_logged_in', None)
    return redirect('/')

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=False)