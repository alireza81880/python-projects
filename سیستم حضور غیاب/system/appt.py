from flask import Flask, render_template, request, redirect, url_for, session
from flask_sqlalchemy import SQLAlchemy
import jdatetime
from models import db, StudentAttendance, Teacher

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'  # مقدار امن انتخاب کن

# مسیر دیتابیس SQLite — در PythonAnywhere باید مسیر را کامل بنویسی
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///attendance.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

# -------------------- ایجاد دیتابیس --------------------
def init_db():
    with app.app_context():
        db.create_all()
        # افزودن استاد پیش‌فرض (در صورت نبود)
        if not Teacher.query.first():
            teacher = Teacher(username='admin', password='1234')
            db.session.add(teacher)
            db.session.commit()
        print("✅ Database initialized.")

# -------------------- صفحه اصلی --------------------
@app.route('/')
def index():
    return render_template('index.html')

# -------------------- ورود استاد --------------------
@app.route('/teacher_login', methods=['GET', 'POST'])
def teacher_login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        teacher = Teacher.query.filter_by(username=username, password=password).first()
        if teacher:
            session['teacher_id'] = teacher.id
            return redirect(url_for('teacher_dashboard'))
        else:
            return render_template('teacher_login.html', error='نام کاربری یا رمز اشتباه است.')
    return render_template('teacher_login.html')

# -------------------- داشبورد استاد --------------------
@app.route('/teacher')
def teacher_dashboard():
    if 'teacher_id' not in session:
        return redirect(url_for('teacher_login'))
    return render_template('teacher.html')

# -------------------- ثبت حضور یا نمره --------------------
@app.route('/mark_attendance', methods=['POST'])
def mark_attendance():
    if 'teacher_id' not in session:
        return redirect(url_for('teacher_login'))

    student_id = request.form['student_id']
    status = request.form['status']
    exam_score = request.form.get('exam_score')

    today_jalali = jdatetime.date.today().strftime("%Y-%m-%d")

    attendance = StudentAttendance(
        student_id=student_id,
        date=today_jalali,
        status=status,
        exam_score=exam_score if exam_score else None
    )
    db.session.add(attendance)
    db.session.commit()

    return redirect(url_for('teacher_dashboard'))

# -------------------- مشاهده جدول حضور --------------------
@app.route('/attendance_table')
def attendance_table():
    if 'teacher_id' not in session:
        return redirect(url_for('teacher_login'))

    records = StudentAttendance.query.all()
    return render_template('attendance_table.html', records=records)

# -------------------- جستجو بر اساس شماره دانشجویی --------------------
@app.route('/search_attendance', methods=['GET', 'POST'])
def search_attendance():
    if 'teacher_id' not in session:
        return redirect(url_for('teacher_login'))

    if request.method == 'POST':
        student_id = request.form['student_id']
        records = StudentAttendance.query.filter_by(student_id=student_id).all()
        return render_template('search_results.html', records=records, student_id=student_id)

    return render_template('search_attendance.html')

# -------------------- مشاهده همه حضورها --------------------
@app.route('/all_attendance')
def all_attendance():
    if 'teacher_id' not in session:
        return redirect(url_for('teacher_login'))

    records = StudentAttendance.query.order_by(StudentAttendance.date.desc()).all()
    return render_template('all_attendance.html', records=records)

# -------------------- خروج استاد --------------------
@app.route('/logout')
def logout():
    session.pop('teacher_id', None)
    return redirect(url_for('index'))

# -------------------- اجرای مستقیم --------------------
if __name__ == '__main__':
    with app.app_context():
        init_db()
    app.run(debug=True)
