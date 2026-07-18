# 泰坦尼克号生存预测（Titanic）

基于 Kaggle Titanic 数据集的二分类任务：预测乘客是否生存（Survived）。

## 项目结构

```
Titanic/
  Data/
    train.csv
    test.csv
  Goal/
    my_titanic_submission.csv
  model_files/
    titanic_scaler.pkl
    titanic_survival_model.pkl
  predicate.ipynb
  readme.md
```

## 环境依赖

建议使用 Python 3.9+。

主要依赖（notebook 中会用到）：

- numpy
- pandas
- matplotlib
- seaborn
- missingno
- scikit-learn

安装示例：

```bash
pip install numpy pandas matplotlib seaborn missingno scikit-learn
```

## 快速开始

1. 确保数据文件存在：
   - `Data/train.csv`
   - `Data/test.csv`
2. 启动 Jupyter Notebook 并运行 `predicate.ipynb`：

```bash
jupyter notebook
```

在 notebook 中按顺序执行单元格，完成数据读取、特征处理、模型训练与评估，并生成预测结果。

## 输出说明

- `Goal/my_titanic_submission.csv`：对测试集的预测结果（用于提交/对比）。
- `model_files/titanic_survival_model.pkl`：训练好的模型文件。
- `model_files/titanic_scaler.pkl`：特征缩放器（如 StandardScaler/MinMaxScaler）文件。

## 常见问题

- 运行时报 `No module named 'missingno'`：安装依赖 `pip install missingno`。
- 图表中文乱码：notebook 已设置 `SimHei` 字体；若本机无该字体，可改为系统已有中文字体或删除该设置。
