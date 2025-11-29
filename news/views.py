from django.shortcuts import render, get_object_or_404
import requests
from django.conf import settings
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from .models import News
from .serializers import NewsSerializer


# [1] 화면 보여주는 역할 (HTML 렌더링)
def index(request):
    return render(request, 'news/index.html')

# [2] 데이터(JSON) 주는 역할 (Axios가 호출할 곳)
@api_view(['GET'])
def news_list(request):
    news_qs = News.objects.all().order_by('-created_at')
    serializer = NewsSerializer(news_qs, many=True)
    return Response(serializer.data)


@api_view(['GET'])
def save_news(request):
    # 1. 네이버 API 요청 준비
    client_id = settings.NAVER_CLIENT_ID
    client_secret = settings.NAVER_CLIENT_SECRET
    query = request.GET.get('q', '파이썬') # 검색어 (기본값: 파이썬)
    
    url = "https://openapi.naver.com/v1/search/news.json"
    headers = {
        "X-Naver-Client-Id": client_id,
        "X-Naver-Client-Secret": client_secret
    }
    params = {"query": query, "display": 5, "sort": "sim"}

    # 2. 외부 API 호출
    response = requests.get(url, headers=headers, params=params)
    
    if response.status_code != 200:
        return Response({"error": "네이버 API 호출 실패"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    data = response.json().get('items', [])
    
    # 3. 데이터 가공 및 저장 (Serializer 활용)
    saved_news_list = []
    
    for item in data:
        # 네이버 데이터 키(key)와 내 모델 필드명이 다를 수 있으므로 매핑
        news_data = {
            'title': item['title'],
            'link': item['link'], # 모델에서 unique=True로 설정했으므로 중복 체크 중요
            'description': item['description'],
            'pub_date': item['pubDate']
        }
        
        # 이미 저장된 뉴스인지 링크로 확인 (중복 방지)
        if News.objects.filter(link=news_data['link']).exists():
            continue

        # Serializer를 통해 데이터 검증 및 저장
        serializer = NewsSerializer(data=news_data)
        if serializer.is_valid():
            serializer.save()
            saved_news_list.append(serializer.data)
        else:
            # 검증 실패 시 로그를 남기거나 무시할 수 있음
            print(f"Validation Error: {serializer.errors}")

    # 4. 결과 응답 (새로 저장된 데이터만 반환)
    return Response({
        "message": "데이터 저장 성공",
        "saved_count": len(saved_news_list),
        "data": saved_news_list
    }, status=status.HTTP_201_CREATED)

@api_view(['POST'])
def bookmark_news(request, news_pk):
    news = get_object_or_404(News, pk=news_pk)
    news.is_bookmarked = not news.is_bookmarked # True <-> False 스위칭
    news.save()
    return Response({"message": "북마크 변경 완료", "is_bookmarked": news.is_bookmarked})