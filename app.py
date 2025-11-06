from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
import os
from datetime import datetime

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///jobs.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# 初始化数据库
db = SQLAlchemy(app)

# 定义岗位模型
class Job(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    company_name = db.Column(db.String(100), nullable=False)
    position_name = db.Column(db.String(100), nullable=False)
    salary = db.Column(db.String(50), nullable=False)
    requirements = db.Column(db.Text, nullable=False)
    location = db.Column(db.String(100))
    posted_date = db.Column(db.DateTime, default=datetime.utcnow)
    status = db.Column(db.String(50), default='未申请')  # 未申请、已申请、面试中、已录用、已拒绝

    def __repr__(self):
        return f'<Job {self.position_name} at {self.company_name}>'

# 创建数据库表
with app.app_context():
    db.create_all()

@app.route('/')
def index():
    # 获取查询参数
    search = request.args.get('search', '')
    status_filter = request.args.get('status', '')
    
    # 构建查询
    query = Job.query
    
    if search:
        query = query.filter(
            (Job.company_name.contains(search)) |
            (Job.position_name.contains(search)) |
            (Job.requirements.contains(search))
        )
    
    if status_filter:
        query = query.filter(Job.status == status_filter)
    
    jobs = query.order_by(Job.posted_date.desc()).all()
    
    # 获取所有状态用于筛选
    statuses = db.session.query(Job.status).distinct().all()
    status_list = [status[0] for status in statuses]
    
    return render_template('index.html', jobs=jobs, search=search, 
                         status_filter=status_filter, statuses=status_list,
                         student_name='王子炎', student_id='20234191')

@app.route('/add', methods=['GET', 'POST'])
def add_job():
    if request.method == 'POST':
        # 获取表单数据
        company_name = request.form['company_name']
        position_name = request.form['position_name']
        salary = request.form['salary']
        requirements = request.form['requirements']
        location = request.form['location']
        status = request.form.get('status', '未申请')
        
        # 创建新岗位记录
        new_job = Job(
            company_name=company_name,
            position_name=position_name,
            salary=salary,
            requirements=requirements,
            location=location,
            status=status
        )
        
        try:
            db.session.add(new_job)
            db.session.commit()
            flash('岗位添加成功！')
            return redirect(url_for('index'))
        except Exception as e:
            flash('添加岗位失败，请重试。')
            return redirect(url_for('add_job'))
    
    return render_template('add.html', student_name='王子炎', student_id='20234191')

@app.route('/edit/<int:job_id>', methods=['GET', 'POST'])
def edit_job(job_id):
    job = Job.query.get_or_404(job_id)
    
    if request.method == 'POST':
        # 更新岗位信息
        job.company_name = request.form['company_name']
        job.position_name = request.form['position_name']
        job.salary = request.form['salary']
        job.requirements = request.form['requirements']
        job.location = request.form['location']
        job.status = request.form['status']
        
        try:
            db.session.commit()
            flash('岗位信息更新成功！')
            return redirect(url_for('index'))
        except Exception as e:
            flash('更新岗位失败，请重试。')
            return redirect(url_for('edit_job', job_id=job_id))
    
    # 获取所有状态选项
    statuses = ['未申请', '已申请', '面试中', '已录用', '已拒绝']
    
    return render_template('edit.html', job=job, statuses=statuses,
                         student_name='王子炎', student_id='20234191')

@app.route('/delete/<int:job_id>', methods=['POST'])
def delete_job(job_id):
    job = Job.query.get_or_404(job_id)
    
    try:
        db.session.delete(job)
        db.session.commit()
        flash('岗位已删除！')
    except Exception as e:
        flash('删除岗位失败，请重试。')
    
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)