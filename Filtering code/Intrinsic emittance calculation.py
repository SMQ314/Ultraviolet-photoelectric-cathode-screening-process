import pandas as pd
import json
import numpy as np
import math
import matplotlib.pyplot as plt
import numpy as np
import re
# 读取json文件
with open('Cs2Tebandstructure.json', 'r') as f:
    data = json.load(f)
# 提取能带数据

bands = data['bands']
efermi = data['efermi']
kpoints1 = data['kpoints']
cbm= data['cbm']['energy']
#print(len(bands['1'][0]))
#print(efermi)
#print(len(kpoints1))
c=[]
v=[]
for i in bands['1']:
    if efermi>max(i):
        v.append(i)
    if efermi<min(i):
        c.append(i)
#print(c,v)
#print(len(v),len(c))
k_point_index=[]
c_energy=[]
v_energy=[]
m_energy=[]
# 费米狄拉克分布
def f(E, Ef, pp, T):
    return np.exp(-(E - Ef) / (pp * T))

# 参数设置
Ef = efermi   # 费米能级
pp = 8.6e-5  # 玻尔兹曼常数，单位 J/K
T = 300  # 温度，单位 K
m=9.11e-31
h1=1.06e-34#单位为J*s
h2=6.58e-16#单位为ev*s
e=0
w=max(0,cbm-0.5)
hw1=np.arange(3,6.2, 0.01)
# 假设 c 和 v 已经定义好
# c = [list1, list2, ..., list18]  # 每个 listi 是一个包含173个数字的列表
# v = [list1, list2, ..., list14]  # 每个 listi 是一个包含173个数字的列表
# K = [k1, k2, ..., k173]  # K 是一个包含173个值的列表
N=0
wi=0
NN=[]
EEE=[]
eee=0
a11 = np.array([1.061969547603766, 0.0, 0.0])
b11 = np.array([0.0, 0.6595104050814903, 0.0])
c11 = np.array([0.0, 0.0, 0.5406618379275258])

# 点乘（内积）
dot_ab = np.dot(a11, b11)
# 32.0
# 叉乘（外积）
d11 = np.cross(b11, c11)
V = np.dot(a11, d11)
g1 = (2 * math.pi / V) * np.cross(b11, c11)
g2 = (2 * math.pi / V) * np.cross(c11, a11)
g3 = (2 * math.pi / V) * np.cross(a11, b11)
# 初始化一个列表来存储满足条件的数据
satisfied_conditions = []
for hw in hw1:
# 遍历 c 中的每个元素
    for i, c_list in enumerate(c):
        # 遍历 v 中的每个元素
        for j, v_list in enumerate(v):
            # 对应元素相减
            diff_list = [c_num - v_num for c_num, v_num in zip(c_list, v_list)]
            # 检查每个差值是否小于光子能量
            for k, (diff, c_num) in enumerate(zip(diff_list, c_list)):
                if diff < hw:
                    # 如果满足条件，将相关数据添加到列表中
                    satisfied_conditions.append({
                        'c_index': i,
                        'v_index': j,
                        'element_index': k,
                        'c_value': c_num,
                        'v_value': v_list[k],
                        'diff_value': diff,
                        'K_value': kpoints1[k]
                    })


                    # 把分数坐标转成真正倒格矢，单位 Å⁻¹
                    # 六角轴不同

                    kx = float(kpoints1[k][0] * g1[0] + kpoints1[k][1] * g2[0] + kpoints1[k][2] * g3[0])
                    ky = float(kpoints1[k][0] * g1[1] + kpoints1[k][1] * g2[1] + kpoints1[k][2] * g3[1])
                    kz = float(kpoints1[k][0] * g1[2] + kpoints1[k][1] * g2[2] + kpoints1[k][2] * g3[2])
                    kx2=kx**2
                    ky2=ky**2
                    if (2*m/h2**2)*(hw-w)-kx2-ky2<=0:
                        pass
                    else:
                        kzout=math.sqrt((2*m/h2**2)*(hw-w)-kx2-ky2)
                        wesp=(4*kz*kzout)/(kz+kzout)**2
                        deta=5*math.e**(-5*(diff-hw))/(1+math.e**(-5*(diff-hw)))**2
                        fv=1/((math.e**(efermi-v_list[k]))/pp*T+1)
                        fc=1/((math.e**(c_num-efermi))/pp*T+1)
                        wiopt=deta*(fv-fc)
                        N1=wiopt*wesp
                        N=N1+N
                        if N!=0:
                            wi =(1/N)*(wiopt * wesp*kx**2)+wi
                            eee=(h1/(m*3e8))*math.sqrt(wi)
    EEE.append(eee)
print(EEE)
plt.figure(figsize=(8, 6))
plt.plot(hw1, EEE, marker='o', linestyle='-', color='blue')
plt.xlabel('hw (eV)')
plt.ylabel('eee (a.u.)')
plt.title('Relationship between hw and eee')
plt.grid(True)
plt.show()







'''
# 将满足条件的数据转换为 DataFrame
df = pd.DataFrame(satisfied_conditions)

# 保存到 Excel 文件
df.to_excel('222satisfied_conditions.xlsx', index=False)

print("满足条件的数据已成功保存到 'satisfied_conditions.xlsx' 文件中。")'''