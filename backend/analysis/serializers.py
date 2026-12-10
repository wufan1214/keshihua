from rest_framework import serializers
from .models import YearStat, TypeStat, DirectorStat, CommentScore

class YearStatSerializer(serializers.ModelSerializer):
    class Meta:
        model = YearStat
        fields = "__all__"

class TypeStatSerializer(serializers.ModelSerializer):
    class Meta:
        model = TypeStat
        fields = "__all__"

class DirectorStatSerializer(serializers.ModelSerializer):
    class Meta:
        model = DirectorStat
        fields = "__all__"

class CommentScoreSerializer(serializers.ModelSerializer):
    class Meta:
        model = CommentScore
        fields = "__all__"
