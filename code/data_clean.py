import pandas as pd
import numpy as np
import os

# 自动创建目录，防止路径不存在报错
os.makedirs("../data", exist_ok=True)

# 读取原始数据（文件名和生成脚本保持一致）
movie_df = pd.read_csv("../data/media_raw.csv", encoding="utf-8-sig")
comment_df = pd.read_csv("../data/comment_raw.csv", encoding="utf-8-sig")

# ========== 清洗影视基础数据 ==========
# 1. 按名称去重
movie_df = movie_df.drop_duplicates(subset="media_name")

# 2. 空值填充
movie_df["director"] = movie_df["director"].fillna("未知")
movie_df["actors"] = movie_df["actors"].fillna("未知")
movie_df = movie_df.dropna(subset=["score", "release_year"])

# 3. 过滤异常值
movie_df = movie_df[(movie_df["score"] >= 0) & (movie_df["score"] <= 10)]
# release_year 本身是int，直接做数值范围过滤
movie_df = movie_df[(movie_df["release_year"] >= 1900) & (movie_df["release_year"] <= 2026)]
movie_df["release_year"] = movie_df["release_year"].astype(int)

# 4. 提取主题材用于统计（分隔符是中文顿号）
movie_df["main_genre"] = movie_df["genre"].str.split("、").str[0].str.strip()

# ========== 清洗评论数据 ==========
# 去重、空值过滤
comment_df = comment_df.drop_duplicates(subset="comment_text")
comment_df = comment_df.dropna(subset=["comment_text"])
comment_df = comment_df[comment_df["comment_text"].str.len() > 0]

# 评分空值用均值填充
comment_df["star"] = comment_df["star"].fillna(comment_df["star"].mean())

# 保存清洗结果
movie_df.to_csv("../data/movie_clean.csv", index=False, encoding="utf-8-sig")
comment_df.to_csv("../data/comment_clean.csv", index=False, encoding="utf-8-sig")

print("数据清洗完成，已输出 movie_clean.csv、comment_clean.csv")
print(f"影视清洗后剩余：{len(movie_df)} 条")
print(f"评论清洗后剩余：{len(comment_df)} 条")
