import csv
import random
import math

# ========== 基础词库 ==========
# 影片类型（按市场占比加权）
GENRES = [
    "剧情", "剧情", "剧情", "喜剧", "喜剧", "动作", "爱情", "科幻",
    "悬疑", "动画", "惊悚", "犯罪", "冒险", "家庭", "奇幻", "战争",
    "历史", "古装", "都市", "青春"
]

# 制片国家/地区
COUNTRIES = [
    "中国大陆", "中国大陆", "中国大陆", "中国香港", "中国台湾",
    "美国", "美国", "韩国", "日本", "英国", "法国", "印度", "泰国"
]

# 姓氏与名字（生成导演、主演）
SURNAMES = ["张", "李", "王", "刘", "陈", "杨", "黄", "赵", "周", "吴",
            "徐", "孙", "马", "朱", "胡", "郭", "何", "高", "林", "郑",
            "王", "李", "张", "陈", "刘", "杨", "黄", "赵", "周", "吴"]
NAMES = ["伟", "芳", "娜", "敏", "静", "强", "磊", "洋", "艳", "勇",
         "军", "杰", "娟", "涛", "明", "超", "秀兰", "霞", "平", "刚",
         "桂英", "丽华", "建国", "建华", "志明", "淑芬", "梓涵", "浩然",
         "子轩", "雨桐", "思琪", "俊豪", "雅婷", "晨曦", "一诺", "宇辰"]

# 片名常用词
TITLE_PREFIX = ["风云", "时光", "青春", "都市", "山海", "长夜", "微光", "繁花",
                "逆流", "破晓", "长安", "金陵", "盛夏", "寒冬", "远方", "归途"]
TITLE_SUFFIX = ["纪事", "传说", "之恋", "之战", "密码", "往事", "日记", "档案",
                "奇缘", "风暴", "深渊", "荣光", "救赎", "追梦", "人间", "岁月"]
TITLE_MID = ["之", "的", "·", "：", "与", "和"]

# 作品类型
WORK_TYPES = ["电影", "电影", "电影", "电影", "电影", "电影", "电视剧", "电视剧", "电视剧"]


# ========== 工具函数 ==========
def random_name():
    """随机生成中文名"""
    return random.choice(SURNAMES) + random.choice(NAMES)


def random_title():
    """随机生成影片名"""
    if random.random() < 0.6:
        # 前缀+中缀+后缀
        return random.choice(TITLE_PREFIX) + random.choice(TITLE_MID) + random.choice(TITLE_SUFFIX)
    else:
        # 四字片名
        return random.choice(TITLE_PREFIX) + random.choice(TITLE_SUFFIX)


def normal_score():
    """生成正态分布评分，集中在5-8分，范围2.0-9.8"""
    score = random.gauss(6.5, 1.5)
    return round(max(2.0, min(9.8, score)), 1)


def weighted_year():
    """加权生成上映年份，近10年占比更高"""
    weights = []
    years = list(range(1990, 2027))
    for y in years:
        if y >= 2018:
            weights.append(8)
        elif y >= 2010:
            weights.append(5)
        elif y >= 2000:
            weights.append(2)
        else:
            weights.append(1)
    return random.choices(years, weights=weights, k=1)[0]


def random_duration(work_type):
    """根据作品类型生成片长"""
    if work_type == "电影":
        return random.randint(80, 180)
    else:
        # 电视剧按单集片长
        return random.randint(40, 60)


# ========== 生成30000条数据 ==========
def generate_movie_data(total=30000, output_path="media_raw.csv"):
    headers = [
        "movie_id", "movie_name", "work_type", "genre",
        "director", "actor1", "actor2", "actor3",
        "release_year", "duration", "country", "score"
    ]

    with open(output_path, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(headers)

        for i in range(1, total + 1):
            work_type = random.choice(WORK_TYPES)
            genre = random.choice(GENRES)
            director = random_name()
            actors = [random_name() for _ in range(3)]
            release_year = weighted_year()
            duration = random_duration(work_type)
            country = random.choice(COUNTRIES)
            score = normal_score()

            # 电视剧名加季数后缀，更真实
            name = random_title()
            if work_type == "电视剧" and random.random() < 0.3:
                name += f" 第{random.randint(1, 4)}季"

            row = [
                i, name, work_type, genre,
                director, actors[0], actors[1], actors[2],
                release_year, duration, country, score
            ]
            writer.writerow(row)

            # 进度提示
            if i % 5000 == 0:
                print(f"已生成 {i} 条...")

    print(f"生成完成，文件：{output_path}，共 {total} 条数据")


if __name__ == "__main__":
    generate_movie_data()
