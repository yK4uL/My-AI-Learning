"""提供学生成绩计算和等级判断功能。"""
def calculate_average(scores):
    """计算平均成绩"""
    return sum(scores)/len(scores)

def get_level(average):
    """根据平均成绩判断等级"""
    if average >= 90:
        return '优秀'
    elif average >= 80:
        return '良好'
    elif average >= 60:
        return '及格'
    else:
        return '不及格'

def get_max_score(scores):
    """获取最高成绩"""
    return max(scores)

if __name__ == '__main__':
    print("学生成绩模块已加载")