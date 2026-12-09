# 안녕하세요, 김영준입니다

> 데이터 정합성과 시스템 안정성에 집착하는 백엔드 개발자입니다.  
> 단순히 동작하는 것에 만족하지 않고, 장애 상황까지 설계합니다.

Velog : [https://velog.io/@k_joon_
](https://velog.io/@k_joon_/posts)
<br>

## 🛠 Tech Stack

**Backend**  
![Java](https://img.shields.io/badge/Java-007396?style=flat-square&logo=openjdk&logoColor=white)
![Spring Boot](https://img.shields.io/badge/Spring_Boot-6DB33F?style=flat-square&logo=springboot&logoColor=white)

**Database**  
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=flat-square&logo=mysql&logoColor=white)
![Redis](https://img.shields.io/badge/Redis-DC382D?style=flat-square&logo=redis&logoColor=white)

<br>

## 📂 Projects

### 🍈 MelonMe

> 인지 발달 치료사를 위한 치료 자료 공유 및 커뮤니티 플랫폼 `2026.01 ~ 현재`  
> 17개 도메인 모놀리식, SSE 알림 서버만 분리  
> `Java` `Spring Boot` `JPA` `PostgreSQL(pg_trgm, pgvector)` `Spring AI` `WebFlux(Netty)` `Redis` `Docker` `GitHub Actions` `AWS EC2`  
> 7인 팀 (백엔드 2 · 프론트 1 · 클라우드 2 · 디자이너 1 · PM 1)  
> 🔗 [melonnetherapists.com](https://www.melonnetherapists.com/) · MAU 29 → 타겟 10,000명 기준 인프라 설계

**담당** · 검색 · SSE 알림 서버 · 도메인 의존 구조 정리

#### 01. 키워드/의미 검색 구현 — 314ms → 0.3ms

`20만 건, 3~4글자 키워드 기준`

- **문제** · `LIKE '%검색어%'`로 Seq Scan 발생, 문자열 일치만 가능해 의미 검색 불가
- **해결**
  - 키워드 검색: **pg_trgm + GIN 인덱스**, `word_similarity` 유사도 정렬
  - 의미 검색: Spring AI 임베딩(1536차원) + **pgvector HNSW 인덱스**
  - **Strategy 패턴**으로 검색 방식을 설정값으로 전환
- **트레이드오프** · Elasticsearch 대신 기존 PostgreSQL 확장 사용 (검색 서버 추가 비용, 백엔드 2명 운영 부담 고려)
- **성과** · 키워드 검색 응답 **314ms → 0.3ms**, 의미 검색 지원, **추가 서버 0대**

#### 02. 순환 참조 제거 — Facade + 도메인 이벤트

- **문제** · 서비스 간 상호 주입으로 `Post → Follow → Scrap → Post` 순환 발생, 서버 기동 실패
  - 비밀글 열람 권한 확인 (Post → Follow)
  - 언팔로우 시 해당 작성자 글 스크랩 취소 (Follow → Scrap)
  - 스크랩 수 변경 시 게시글 인기도 재계산 (Scrap → Post)
- **해결** · 상황별로 의존 정리 방법을 나눔
  - 여러 도메인을 하나의 흐름으로 묶는 작업 → **Facade** (`FollowFacade`가 언팔로우와 스크랩 취소를 함께 처리)
  - 주 작업 뒤에 따라오는 부수 작업 → **도메인 이벤트** (스크랩·반응 변경 시 `PopularityRecalculationEvent` 발행, 게시글 쪽 리스너가 재계산)
- **트레이드오프** · 이벤트는 호출 흐름이 코드에 드러나지 않아 순환 발생 지점과 공통 후처리에만 적용, 나머지 호출 42곳(78%)은 직접 호출 유지
- **성과** · 도메인 간 순환 참조 **0건**, 의존 규칙을 팀 코드 컨벤션(CLAUDE.md)에 추가해 공유. 동기 이벤트로 반응 저장과 인기도 재계산을 한 트랜잭션에서 처리해 정합성 유지

#### 03. SSE 알림 서버 분리 — 동시 연결 6,268(OOM) → 20,000

`t3.small, 힙 768MB, 동일 조건 부하 테스트`

- **문제** · Tomcat에서 SSE 연결을 유지하는 동안 Request 객체와 버퍼가 해제되지 않아 연결당 힙 약 **103KB** 점유 → **6,268 연결에서 OOM**
- **해결**
  - SSE 전송 계층만 **WebFlux(Netty) 서버로 분리** → 연결당 힙 약 **27KB**
  - API 서버가 **Redis Pub/Sub**로 알림을 발행하고, 알림 서버가 구독해 전송
- **트레이드오프** · 전체 WebFlux 전환 대신 SSE만 분리해 기존 JPA 코드 유지, 서버 1대 추가
- **성과** · **20,000 동시 연결 실패 0건** (약 3.2배), 연결당 힙 **74% 감소**, 부하 시 스레드 **219 → 19**

#### 운영 안정성

- DB **커넥션 획득 / 쿼리 실행 이중 fail-fast 타임아웃** 적용 → 슬로우 쿼리·커넥션 풀 고갈이 요청 전체로 번지지 않도록 차단
- **OOM 시 힙덤프 자동 생성 + GC 로깅**, 로그 경로를 호스트 볼륨에 마운트 → 컨테이너가 종료돼도 사후 분석 자료 보존

<br>

### 🔖 KEEPING

> QR 기반 매장 포인트 선결제 서비스 `SSAFY 특화 프로젝트 2025` · `성능/정합성 개선 개인 진행 2026`  
> 결제 서버와 지갑 서버가 각자 DB를 갖는 MSA 구조  
> `Java` `Spring Boot` `JPA` `MySQL` `Redis` `Caffeine` `Resilience4j` `Docker` `AWS EC2` `k6` `Prometheus` `JFR`  
> 백엔드 3 · 프론트 3

**담당** · 결제 서버 · 분산 결제 정합성/복구 · 성능 개선 · 포인트 원장

#### 01. 결제 정합성 — 응답이 끊겨도 돈이 맞는 결제/복구 흐름

`차감 응답 지연 · 복구 중 지갑 서버 중단 · DB 락 경합 주입 테스트`

- **문제** · QR 결제 시 결제 서버가 지갑 서버에 잔액 차감을 요청. 지갑은 차감을 끝냈는데 응답이 늦으면 결제 서버는 실패로 처리 → 고객 잔액만 빠지는 불일치. 재시도하면 이중 차감 위험
- **해결**
  - 고객 요청 키(A)와 서버 차감 키(B, `capture:결제ID`)를 분리. 키 B 기록과 잔액 차감을 한 트랜잭션으로 커밋해 같은 결제의 차감은 한 번만 실행
  - 결제 상태는 낙관 락(`@Version`), 잔액은 비관 락
  - 차감 응답이 3초 안에 없으면 재전송하지 않고 결제를 `UNCERTAIN`(결과 미확정)으로 별도 커밋(`REQUIRES_NEW`) 후 504 응답
  - 복구 스케줄러가 키 B를 `CANCELLED`로 먼저 INSERT 시도 → 성공하면 차감 전이므로 결제 취소, 키 중복이면 이미 차감된 것이므로 환불 (10회 실패 시 Slack 알림)
  - 결제/복구 서킷브레이커를 분리해 결제 차단 중에도 복구는 동작
- **성과** · `UNCERTAIN` **21건 전부 자동 정리** (환불 16 · 차감 전 취소 5), 잔액과 Lot 합계 **불일치 0건**

#### 02. 성능 개선 — 서버 증설 없이 결제 성공률 74% → 100%

`t3.medium 1대 · 결제와 지갑 조회 동시 부하(조회 440 RPS)`

- **문제** · 조회 부하 440 RPS에서 결제 성공률 74%, 승인 p95 3.3초. 커넥션 풀 3배 증설, 서버 분리로는 변화 없음
- **원인 분석** · DB는 정상(슬로우 쿼리·락 대기 0). JFR 결과 CPU 포화 — 앱 코드 비중 0.4%, 요청당 DB 왕복 6.9회마다 프레임워크를 지나는 처리 비용이 대부분
- **해결**
  - 매장/고객/메뉴를 **Caffeine 로컬 캐시**로 전환(잔액 제외) → 요청당 DB 왕복 **6.9 → 3.7회**
  - 잔액 조회 3회를 **JOIN FETCH 1회**로 통합
- **검증** · k6를 VU 고정(닫힌 모델)에서 초당 요청 고정(열린 모델)으로 바꿔 같은 투입량끼리 비교 → 반복 측정 변동계수 20.6% → 0.15%
- **성과** · 서버 1대 그대로 결제 성공률 **74% → 100%**, 승인 p95 **3.3초 → 0.85초**

#### 03. 포인트 원장 — 충전 단위(Lot)로 만료·차감 관리

`Lot FIFO 차감 · 동시 결제 정합성`

- **문제** · 충전마다 유효기간이 달라 잔액 숫자 하나로는 어느 충전분이 먼저 만료되는지 관리 불가. 동시 결제 시 같은 잔액이 두 번 차감될 위험
- **해결**
  - 충전 1건을 Lot으로 저장하고 먼저 충전한 Lot부터 차감(**FIFO**)
  - 잔여량·만료 여부를 WHERE 조건에 넣은 **단일 UPDATE(조건부 원자 차감)**
  - 같은 지갑의 동시 결제는 **비관적 락**으로 순서 보장
- **고민** · 잔액 컬럼 하나로는 만료·환불 때 어느 충전분을 소멸하거나 되돌릴지 알 수 없음. Lot을 원장으로 두고, 잔액은 결제 직렬화(비관적 락) 기준이 되는 파생값으로 유지. 두 값이 어긋나지 않도록 **매일 대사 배치**로 확인
- **성과** · Lot 2개에 걸친 3,500원 결제에서 오래된 Lot부터 차감(2,000원 전액 → 다음 Lot 1,500원), 환불은 원래 차감한 Lot으로 복원. 결제·환불 **56건 테스트 후 Lot 합계와 잔액 일치**

<br>

## 📬 Contact

[![Gmail](https://img.shields.io/badge/bill5500@naver.com-03C75A?style=flat-square&logo=naver&logoColor=white)](mailto:bill5500@naver.com)
<br>
