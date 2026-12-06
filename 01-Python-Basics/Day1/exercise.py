#个人信息
study_direction='Python+AI'
study_time='每天一小时'
study_current='初学者'
print(f"学习方向：{study_direction},学习时长：{study_time},当前阶段{study_current}")

#成绩计算
scores = [80, 85, 90, 95, 88]
print('总成绩：',sum(scores))
print('平均成绩：',f"{sum(scores)/len(scores)}")
print('最高成绩：',max(scores))
print('最低成绩：',min(scores))

#学生信息
student = {    
"name":"Tom",    
"age":20,
"major":"计算机科学与技术",
"study_target":"大师"
}
print(f"姓名：{student['name']}，年龄：{student['age']}，专业：{student['major']}，学习目标：{student['study_target']}")