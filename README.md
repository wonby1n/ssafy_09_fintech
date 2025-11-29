# 📰 Smart News Collector (뉴스 수집 및 스크랩 서비스)

> **Django REST Framework(DRF)**와 **Axios**를 활용하여 네이버 뉴스 데이터를 수집·저장하고, 비동기 통신을 통해 SPA(Single Page Application)처럼 동작하는 뉴스 대시보드입니다.

## 📖 프로젝트 소개
이 프로젝트는 외부 API(Naver Developers News API)를 연동하여 사용자가 원하는 키워드의 뉴스를 실시간으로 수집하고, 데이터베이스에 저장된 뉴스를 편리하게 조회 및 관리할 수 있는 웹 애플리케이션입니다.

기존의 페이지 새로고침 방식이 아닌, **Axios를 이용한 비동기 데이터 처리**를 통해 빠르고 쾌적한 사용자 경험(UX)을 제공합니다.

---

## 🛠️ 기술 스택 (Tech Stack)

### **Backend**
* ![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python)
* ![Django](https://img.shields.io/badge/Django-5.0-092E20?logo=django)
* ![DRF](https://img.shields.io/badge/Django%20REST%20Framework-3.14-red?logo=django)

### **Frontend**
* ![JavaScript](https://img.shields.io/badge/JavaScript-ES6-yellow?logo=javascript)
* ![Axios](https://img.shields.io/badge/Axios-Async-purple?logo=axios)
* ![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-7952B3?logo=bootstrap)

### **API & DB**
* **Naver Search API** (뉴스 검색)
* **SQLite** (기본 데이터베이스)

---

## ✨ 주요 기능 (Key Features)

### 1️⃣ 뉴스 데이터 수집 (Data Collection)
* 상단 검색창에 키워드를 입력하면 **Naver News API**를 호출합니다.
* 검색된 데이터 중 중복되지 않은 새로운 기사만 **DB에 자동으로 저장**합니다.

### 2️⃣ 비동기 뉴스 목록 조회 (Async List View)
* 페이지 새로고침 없이 **Axios**를 통해 DB에 저장된 뉴스 목록을 불러옵니다.
* 최신순으로 정렬된 뉴스 카드를 좌측 패널에서 확인할 수 있습니다.

### 3️⃣ 상세 내용 보기 (Detail View)
* 목록에서 뉴스를 클릭하면 우측 패널에 즉시 상세 내용이 렌더링됩니다.
* 기사 요약, 원문 링크, 발행일 등을 확인할 수 있습니다.

### 4️⃣ 북마크 기능 (Bookmark System)
* 관심 있는 기사는 **★ 북마크** 버튼을 눌러 저장할 수 있습니다.
* 북마크 상태는 DB에 즉시 반영되며, 목록에서도 시각적으로(노란 별) 구분됩니다.

### 5️⃣ Modern UI Design
* **Card UI**와 **Paper Panel** 디자인을 적용하여 깔끔하고 가독성 높은 인터페이스를 제공합니다.
* 반응형 레이아웃(Bootstrap Grid)을 사용하여 다양한 화면 크기에 대응합니다.

---

## 📡 API 명세 (API Endpoints)

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/news/` | 메인 대시보드 페이지 렌더링 (HTML) |
| `GET` | `/news/api/list/` | 저장된 뉴스 전체 목록 조회 (JSON) |
| `GET` | `/news/save/?q={keyword}` | 네이버 API 호출 및 DB 저장 |
| `POST` | `/news/{id}/bookmark/` | 특정 뉴스 북마크 상태 토글 (ON/OFF) |

---

## 📂 폴더 구조 (Structure)

```bash
mypjt/
 ├── manage.py
 ├── mypjt/            # 프로젝트 설정
 ├── news/             # 뉴스 앱 (Core Logic)
 │    ├── models.py    # News 모델 정의
 │    ├── views.py     # API 로직 및 뷰 처리
 │    ├── urls.py      # URL 라우팅
 │    ├── serializers.py # 데이터 직렬화 (DRF)
 │    └── templates/   # HTML 템플릿
 │         └── news/
 │              ├── base.html  # 공통 레이아웃
 │              └── index.html # 메인 대시보드
 └── requirements.txt
 ```