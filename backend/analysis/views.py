from django.db.models import Sum
from django.http import JsonResponse
from .models import YearStat, TypeStat, DirectorStat, CommentScore
from .models import CountryStat, ScoreRangeStat


# 首页 KPI 聚合接口：一次请求返回大屏顶部指标
def overview(request):
    total = YearStat.objects.aggregate(t=Sum("movie_count"))["t"] or 0

    # 平均评分：按各类型的影片数加权（避免直接对类型均值取平均造成偏差）
    type_rows = list(TypeStat.objects.values("movie_count", "avg_score"))
    cnt = sum(r["movie_count"] for r in type_rows)
    weighted = sum(r["movie_count"] * r["avg_score"] for r in type_rows)
    avg_score = round(float(weighted) / cnt, 1) if cnt else 0

    data = {
        "total_movies": total,
        "avg_score": avg_score,
        "genre_count": TypeStat.objects.count(),
        "country_count": CountryStat.objects.count(),
    }
    return JsonResponse({"code": 200, "data": data})


# 年度数据接口
def year_stat(request):
    data = list(
        YearStat.objects.all().values(
            "release_year", "movie_count", "avg_score", "total_duration"
        )
    )
    return JsonResponse({"code": 200, "data": data})


# 类型数据接口
def type_stat(request):
    data = list(
        TypeStat.objects.all().order_by("-movie_count").values(
            "genre", "movie_count", "avg_score"
        )
    )
    return JsonResponse({"code": 200, "data": data})


# 导演数据接口
def director_stat(request):
    data = list(
        DirectorStat.objects.order_by("-movie_count").values(
            "director", "movie_count", "avg_score", "total_duration"
        )
    )
    return JsonResponse({"code": 200, "data": data})


# 评论评分数据接口
def comment_score(request):
    data = list(
        CommentScore.objects.order_by("-score").values(
            "movie_name", "score", "comment_total"
        )
    )
    return JsonResponse({"code": 200, "data": data})



# 制片国家数据接口
def country_stat(request):
    data = list(
        CountryStat.objects.order_by("-movie_count").values(
            "country", "movie_count", "avg_score"
        )
    )
    return JsonResponse({"code": 200, "data": data})


# 评分区间数据接口
def score_range_stat(request):
    data = list(
        ScoreRangeStat.objects.all().values("score_range", "movie_count")
    )
    return JsonResponse({"code": 200, "data": data})
