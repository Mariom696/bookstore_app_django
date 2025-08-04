from rest_framework import serializers
from .models import Author ,Book
from datetime import date

class AuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Author
        fields = '__all__'

class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = '__all__'

    def validate_title(self, value):
        author = self.initial_data.get('author')
        if Book.objects.filter(title=value, author=author).exists():
            raise serializers.ValidationError(" title already exists for this author")
        return value

    def vaildate_date(self, value):
        if value > date.today():
            raise serializers.ValidationError("published date can not be in the future")
        return value