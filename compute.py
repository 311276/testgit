import numpy as np

# 创建数组
print("1. 数组创建：")
arr1 = np.array([1, 2, 3, 4, 5])
arr2 = np.arange(0, 10, 2)  # 从0到10，步长为2
arr3 = np.zeros((3, 3))     # 3x3的全0数组
arr4 = np.ones((2, 4))      # 2x4的全1数组

print("arr1:", arr1)
print("arr2:", arr2)
print("arr3:\n", arr3)
print("arr4:\n", arr4)

# 数学运算
print("\n2. 数学运算：")
print("arr1 + 10:", arr1 + 10)          # 每个元素加10
print("arr1 * 2:", arr1 * 2)            # 每个元素乘2
print("arr1的平方:", arr1 ** 2)          # 每个元素平方
print("arr1 + arr2:", arr1[:5] + arr2)  # 数组相加

# 统计计算
print("\n3. 统计计算：")
print("arr1的和:", np.sum(arr1))
print("arr1的平均值:", np.mean(arr1))
print("arr1的最大值:", np.max(arr1))
print("arr1的最小值:", np.min(arr1))
print("arr1的标准差:", np.std(arr1))

# 矩阵操作
print("\n4. 矩阵操作：")
matrix = np.array([[1, 2], [3, 4]])
print("矩阵:\n", matrix)
print("矩阵转置:\n", matrix.T)
print("矩阵行列式:", np.linalg.det(matrix))

# 随机数生成
print("\n5. 随机数：")
random_arr = np.random.rand(5)  # 5个0-1的随机数
print("5个随机数:", random_arr)