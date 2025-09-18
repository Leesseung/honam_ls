import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from locations.models import Location

# 호남 지역 샘플 장소 데이터
sample_locations = [
    {"name": "전주 한옥마을", "address": "전북 전주시 완산구 기린대로 99", "latitude": 35.8150, "longitude": 127.1530, "category": "sight", "description": "전통 한옥이 잘 보존된 마을"},
    {"name": "순천만습지", "address": "전남 순천시 순천만길 513-25", "latitude": 34.8880, "longitude": 127.4950, "category": "nature", "description": "갯벌과 갈대밭이 아름다운 습지"},
    {"name": "광주 5.18기념공원", "address": "광주 북구 중흥동 1가", "latitude": 35.1470, "longitude": 126.9200, "category": "museum", "description": "5.18 민주화운동을 기리는 공원"},
    {"name": "목포 유달산", "address": "전남 목포시 유달동", "latitude": 34.8080, "longitude": 126.3950, "category": "sight", "description": "목포의 대표적인 명산"},
    {"name": "여수 밤바다", "address": "전남 여수시 중앙동", "latitude": 34.7600, "longitude": 127.6620, "category": "sight", "description": "아름다운 야경으로 유명한 해안"},
    {"name": "담양 죽녹원", "address": "전남 담양군 담양읍 죽녹원로 119", "latitude": 35.3200, "longitude": 126.9880, "category": "nature", "description": "대나무 숲이 아름다운 공원"},
    {"name": "전주 비빔밥 맛집", "address": "전북 전주시 완산구", "latitude": 35.8200, "longitude": 127.1500, "category": "food", "description": "정통 전주 비빔밥 전문점"},
    {"name": "광주 송정동 떡갈비", "address": "광주 광산구 송정동", "latitude": 35.1400, "longitude": 126.7900, "category": "food", "description": "광주 대표 떡갈비 맛집"},
    {"name": "여수 갓김치", "address": "전남 여수시 중앙동", "latitude": 34.7600, "longitude": 127.6600, "category": "food", "description": "여수 특산 갓김치 전문점"},
    {"name": "전주 한지공예 체험관", "address": "전북 전주시 완산구", "latitude": 35.8150, "longitude": 127.1550, "category": "museum", "description": "전통 한지 공예를 체험할 수 있는 곳"},
]

for loc_data in sample_locations:
    location, created = Location.objects.get_or_create(
        name=loc_data["name"],
        defaults=loc_data
    )
    if created:
        print(f"Created: {location.name}")
    else:
        print(f"Already exists: {location.name}")

print("Sample data creation completed!")
