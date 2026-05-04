from rest_framework import serializers
from django.contrib.auth import get_user_model

from .models import Category, Book, Comment

User = get_user_model()

class RegisterSerializer(serializers.ModelSerializer):
    password1 = serializers.CharField(min_length=8, max_length = 111, write_only=True)
    password2 = serializers.CharField(min_length=8, max_length = 111, write_only=True)
    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')

    def validate_username(self, value):
        if User.objects.filter(username=value).exists():
            raise serializers.ValidationError('bu username bor')
        
        return value
    
    def validate_email(self, value):
        if '@' not in value and '.' not in value:
            raise serializers.ValidationError("emailda '@' va '.' bolishi shart ")
        return value
    
    def validate(self, attrs):
        password1 = attrs.get('password1')
        password2 = attrs.get('password2')

        if password1 != password2:
            raise serializers.ValidationError({
                'password' : 'Passwords not match'
            })
        return attrs
    
    def create(self, validated_data):
        validated_data.pop('password2')
        password = validated_data.pop('password1')
        return User.objects.create_user(**validated_data, password=password)



class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = '__all__'

    def validate_text(self, value):
        if len(value) > 200:
            raise serializers.ValidationError('200 dan kam soz bolishi kerak')
                

    

class BookSerializer(serializers.ModelSerializer):
    comments = serializers.StringRelatedField(many=True)
    comments = serializers.PrimaryKeyRelatedField(many=True, read_only=True)
    comments = serializers.HyperlinkedRelatedField(many=True, read_only=True, view_name = 'comment-detail')
    comments = serializers.SlugRelatedField(many=True, read_only=True, slug_field = 'user')
    url = serializers.HyperlinkedIdentityField(view_name='book-detail')

    comments = CommentSerializer()


    class Meta:
        model = Book
        fields = '__all__'

    def validate_title(self, value):
        if len(value) < 3:
            raise serializers.ValidationError("Nomi juda qisqa")
        return value
    
    def validate_price(self, value):
        if value <= 0:
            raise serializers.ValidationError("Narx 0 dan katta bolishi kerak")
        return value




class CategorySerializer(serializers.ModelSerializer):
    books = serializers.StringRelatedField(many=True)
    books = serializers.PrimaryKeyRelatedField(many=True, read_only=True)
    books = serializers.HyperlinkedRelatedField(many=True, read_only=True, view_name='book-detail')
    books = serializers.SlugRelatedField(many=True, read_only=True, slug_field='title')
    url = serializers.HyperlinkedIdentityField(view_name = 'category-detail')

    book = BookSerializer(many=True)

    class Meta:
        model = Category
        fields = '__all__'
        read_only_fields = ['id']
        
    def validate_name(self, value):
        if len(value) < 3:
            raise serializers.ValidationError("Category nomi 3 ta belgidan koproq bolishi kerak")
        return value
    