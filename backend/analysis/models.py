from django.db import models


# 年度统计表 dws_year_stat
class YearStat(models.Model):
    release_year = models.IntegerField(verbose_name="上映年份")
    movie_count = models.IntegerField(verbose_name="影片数量")
    avg_score = models.DecimalField(max_digits=3, decimal_places=1, verbose_name="平均评分")
    total_duration = models.IntegerField(verbose_name="总片长")

    class Meta:
        db_table = "dws_year_stat"
        managed = False


# 类型统计表 dws_type_stat
class TypeStat(models.Model):
    genre = models.CharField(max_length=50, verbose_name="影片类型")
    movie_count = models.IntegerField(verbose_name="影片数量")
    avg_score = models.DecimalField(max_digits=3, decimal_places=1, verbose_name="平均评分")

    class Meta:
        db_table = "dws_type_stat"
        managed = False


# 导演统计表 dws_director_stat
class DirectorStat(models.Model):
    director = models.CharField(max_length=100, verbose_name="导演")
    movie_count = models.IntegerField(verbose_name="影片数量")
    avg_score = models.DecimalField(max_digits=3, decimal_places=1, verbose_name="平均评分")
    total_duration = models.IntegerField(verbose_name="总片长")

    class Meta:
        db_table = "dws_director_stat"
        managed = False


# 评论评分关联表 dws_comment_score
class CommentScore(models.Model):
    movie_id = models.IntegerField(primary_key=True, verbose_name="影片ID")
    movie_name = models.CharField(max_length=200, verbose_name="影片名称")
    score = models.DecimalField(max_digits=3, decimal_places=1, verbose_name="评分")
    comment_total = models.IntegerField(verbose_name="评论总数")

    class Meta:
        db_table = "dws_comment_score"
        managed = False

# 制片国家统计表 dws_country_stat
class CountryStat(models.Model):
    country = models.CharField(max_length=50, verbose_name="制片国家")
    movie_count = models.IntegerField(verbose_name="影片数量")
    avg_score = models.DecimalField(max_digits=3, decimal_places=1, verbose_name="平均评分")

    class Meta:
        db_table = "dws_country_stat"
        managed = False


# 评分区间统计表 dws_score_range_stat
class ScoreRangeStat(models.Model):
    score_range = models.CharField(max_length=20, verbose_name="评分区间")
    movie_count = models.IntegerField(verbose_name="影片数量")

    class Meta:
        db_table = "dws_score_range_stat"
        managed = False
