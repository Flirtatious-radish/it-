from app import app, db, Job
from datetime import datetime, timedelta
import random

# 初始数据列表
job_data = [
    {
        'company_name': '阿里巴巴',
        'position_name': '高级前端工程师',
        'salary': '25K-40K/月',
        'requirements': '1. 本科及以上学历，计算机相关专业\n2. 5年以上前端开发经验\n3. 精通React、Vue等主流前端框架\n4. 熟悉Node.js开发\n5. 有大型项目经验优先',
        'location': '杭州',
        'status': '未申请'
    },
    {
        'company_name': '腾讯',
        'position_name': 'Java后端开发工程师',
        'salary': '20K-35K/月',
        'requirements': '1. 本科及以上学历，计算机相关专业\n2. 3年以上Java开发经验\n3. 熟悉Spring Boot、Spring Cloud等框架\n4. 熟悉MySQL、Redis等数据库\n5. 良好的沟通能力和团队协作精神',
        'location': '深圳',
        'status': '已申请'
    },
    {
        'company_name': '百度',
        'position_name': '数据分析师',
        'salary': '18K-30K/月',
        'requirements': '1. 本科及以上学历，统计学、数学、计算机相关专业\n2. 精通SQL，熟悉Python/R等数据分析工具\n3. 有大数据分析经验\n4. 良好的逻辑思维能力',
        'location': '北京',
        'status': '面试中'
    },
    {
        'company_name': '字节跳动',
        'position_name': '产品经理',
        'salary': '25K-45K/月',
        'requirements': '1. 本科及以上学历\n2. 3年以上互联网产品经理经验\n3. 优秀的产品思维和用户体验意识\n4. 有短视频或社交产品经验优先',
        'location': '北京',
        'status': '已申请'
    },
    {
        'company_name': '美团',
        'position_name': '测试工程师',
        'salary': '15K-25K/月',
        'requirements': '1. 本科及以上学历，计算机相关专业\n2. 2年以上测试经验\n3. 熟悉自动化测试工具\n4. 了解敏捷开发流程\n5. 有性能测试经验优先',
        'location': '北京',
        'status': '未申请'
    },
    {
        'company_name': '京东',
        'position_name': 'Python开发工程师',
        'salary': '18K-32K/月',
        'requirements': '1. 本科及以上学历，计算机相关专业\n2. 3年以上Python开发经验\n3. 熟悉Django、Flask等框架\n4. 熟悉Linux系统\n5. 有大数据或AI相关经验优先',
        'location': '北京',
        'status': '已录用'
    },
    {
        'company_name': '华为',
        'position_name': '网络工程师',
        'salary': '16K-28K/月',
        'requirements': '1. 本科及以上学历，通信、计算机相关专业\n2. 3年以上网络规划和实施经验\n3. 熟悉华为网络设备\n4. 持有HCIE认证优先',
        'location': '深圳',
        'status': '已拒绝'
    },
    {
        'company_name': '网易',
        'position_name': 'UI设计师',
        'salary': '15K-25K/月',
        'requirements': '1. 本科及以上学历，设计相关专业\n2. 2年以上UI设计经验\n3. 精通Figma、Sketch等设计工具\n4. 有优秀的审美能力和用户体验意识\n5. 有作品集优先',
        'location': '杭州',
        'status': '面试中'
    }
]

# 添加初始数据
def init_data():
    with app.app_context():
        # 检查是否已有数据
        if Job.query.count() > 0:
            print("数据库中已有数据，跳过初始化")
            return
        
        print("开始添加初始数据...")
        
        for idx, job_info in enumerate(job_data):
            # 为每个岗位随机生成发布日期（最近30天内）
            random_days = random.randint(0, 30)
            posted_date = datetime.utcnow() - timedelta(days=random_days)
            
            job = Job(
                company_name=job_info['company_name'],
                position_name=job_info['position_name'],
                salary=job_info['salary'],
                requirements=job_info['requirements'],
                location=job_info['location'],
                status=job_info['status'],
                posted_date=posted_date
            )
            db.session.add(job)
            print(f"添加岗位 {idx+1}/{len(job_data)}: {job.company_name} - {job.position_name}")
        
        try:
            db.session.commit()
            print(f"成功添加 {len(job_data)} 条岗位数据")
        except Exception as e:
            print(f"添加数据失败: {e}")
            db.session.rollback()

if __name__ == '__main__':
    init_data()