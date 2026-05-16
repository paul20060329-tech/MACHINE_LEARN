# 朴素贝叶斯分类器

class NaiveBayes:
    # 初始化功能（准备空间）
    def __init__(self):
        self.prior = {}       # 存【先验概率】：P(去玩)、P(不去玩)
        self.cond_prob = {}   # 存【条件概率】：P(晴天|去玩)、P(舒适|不去玩)

    # 训练功能（学习数据）
    # 喂入历史数据，计算出所有先验概率 + 条件概率
    def fit(self, X, y):#X：特征数据（天气、温度），y：标签数据（去玩 1 / 不去玩 0）
        total_samples = len(y)# 总样本数
        classes = set(y) # 所有分类（比如：去、不去）

        # 1. 计算先验概率
        for c in classes:
            # 统计这个类别有多少个样本
            count_c = sum(1 for label in y if label == c)
            # 先验概率 = 该类别数量 / 总样本
            self.prior[c] = count_c / total_samples

        # 2. 计算条件概率
        for c in classes: # 遍历每个类别（去/不去）
            self.cond_prob[c] = {}
            for feat_idx in range(len(X[0])):# 遍历每个特征（天气、温度）
                self.cond_prob[c][feat_idx] = {}
                c_samples = [X[i] for i in range(total_samples) if y[i] == c]# 该类别下的所有样本
                feat_values = set(sample[feat_idx] for sample in c_samples)# 统计这个特征的所有取值（晴天/阴天/雨天）
                for val in feat_values:
                    count_val = sum(1 for s in c_samples if s[feat_idx] == val)# 特征=这个值的样本数量
                    self.cond_prob[c][feat_idx][val] = count_val / len(c_samples)# 条件概率 = 特征取值数 / 该类别总样本数

    # 预测功能
    def predict(self, sample):
        max_prob = -1
        best_class = None

        # 遍历所有类别，计算 后验概率
        for c in self.prior:
            # 核心公式：P(类别|特征) = P(类别) * P(特征1|类别) * P(特征2|类别)
            prob = self.prior[c]
            for feat_idx, feat_val in enumerate(sample):
                # 防止概率为0（没见过的特征，概率设为0.01）
                prob *= self.cond_prob[c][feat_idx][feat_val] if feat_val in self.cond_prob[c][feat_idx] else 0.01

            # 保留概率最大的类别
            if prob > max_prob:
                max_prob = prob
                best_class = c
        return best_class


# ===================== 测试代码 =====================
if __name__ == "__main__":
    # 训练数据：[天气, 温度]
    # 天气：晴天=0, 阴天=1, 雨天=2
    # 温度：热=0, 舒适=1, 冷=2
    X_train = [
        [0, 0], [0, 1], [1, 0], [2, 1], [2, 2],
        [2, 2], [1, 2], [0, 1], [0, 0], [1, 1]
    ]
    # 对应标签：1=去玩, 0=不去玩
    y_train = [1, 1, 1, 0, 0, 0, 1, 0, 1, 1]

    # 1. 创建贝叶斯模型
    nb = NaiveBayes()
    # 2. 训练
    nb.fit(X_train, y_train)
    # 3. 预测
    test_sample = [0, 1]  # 天气=晴天，温度=舒适
    result = nb.predict(test_sample)

    print(f"输入特征：天气=晴天，温度=舒适")
    print(f"预测结果：{'去玩' if result == 1 else '不去玩'}")