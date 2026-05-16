import pandas as pd

# 1. 用绝对路径读取文件（复制你自己的完整路径）
df = pd.read_csv(r"C:\Users\ASUS\OneDrive\桌面\PYTHON\10_Data_Analysis\2-Small_Project\6- Police\data\pre_police.csv")

# 2. 列名中英文对照（精准警务翻译）
column_mapping = {
    "stop_date": "拦截日期",
    "stop_time": "拦截时间",
    "country_name": "国家名称",
    "driver_gender": "司机性别",
    "driver_age_raw": "原始年龄数据",
    "driver_age": "司机年龄",
    "driver_race": "司机种族",
    "violation_raw": "原始违法描述",
    "violation": "违法类型",
    "search_conducted": "是否进行搜查",
    "search_type": "搜查类型",
    "stop_outcome": "拦截结果",
    "is_arrested": "是否逮捕",
    "stop_duration": "拦截时长",
    "drugs_related_stop": "是否涉毒拦截"
}

# 3. 替换列名
df.rename(columns=column_mapping, inplace=True)

# 4. 保存为新CSV（同样用绝对路径，避免找不到）
df.to_csv(r"C:\Users\ASUS\OneDrive\桌面\PYTHON\10_Data_Analysis\2-Small_Project\6- Police\data\cn_police.csv", index=False, encoding="utf-8-sig")

print("✅ 转换完成！已生成：cn_police.csv")