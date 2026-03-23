import numpy as np
import math
# 任意三维向量
a = np.array([0.00000, 5.82358, 6.05187])
b = np.array([3.09215, 1.55431e-15, 6.05187])
c = np.array([3.09215, 5.82358, -4.51226e-16])

# 点乘（内积）
dot_ab = np.dot(a, b)
      # 32.0

# 叉乘（外积）
d = np.cross(b, c)
V=np.dot(a, d)
g1=(2*math.pi/V)*np.cross(b, c)
g2=(2*math.pi/V)*np.cross(c, a)
g3=(2*math.pi/V)*np.cross(a, b)
print(g1,g2,g3)
KG=(1/2)*(g1+g3)
GM=(1/2)*(g1+g2)

print('a.(b*c) =',V,'\n',g1,'\n',g2,'\n',g3,'\n',KG,'\n',GM)
print(math.sqrt((KG[0]**2)+(KG[1]**2)+(KG[2]**2)))
print(math.sqrt((GM[0]**2)+(GM[1]**2)+(GM[2]**2)))