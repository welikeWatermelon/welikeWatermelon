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

> QR 기반 디지털 장부 선결제 서비스 `2025.10 ~ 2025.12`
> `Java` `Spring Boot` `JPA` `MySQL` `Redis` `AWS`
> 백엔드 3 · 프론트 3

**담당** · QR 결제 서버 분리 · 캐싱 · 분산 환경 정합성

#### 성능

- QR 결제·지갑 서비스가 한 서버에 묶여 발생한 부하를 **서버 분리 + Redis 캐싱(Webhook 즉시 갱신)** 으로 해결 → 결제 저하 비율 **4.2배 → 1.74배**, 응답 시간 **1,084ms → 262ms**
- 커넥션 풀 부재로 인한 TIME_WAIT 누적·포트 고갈 위험을 **HttpClient5 커넥션 풀 + 벌크헤드**로 해소, **리틀의 법칙**으로 풀 크기 산정, `ss`·`tcpdump`로 연결 재사용 검증

#### 분산 환경 정합성

- 서버 분리로 발생한 중복 결제·잔액 차감 실패를 **멱등키 기반 중복 차단 + 미확정 상태 자동 복구**로 해결
- 매장별 선결제 포인트를 **충전 단위(Lot) FIFO 원장 + 조건부 원자 차감(단일 UPDATE 검증) + 비관락**으로 관리 → 동시 결제에도 정확한 잔액/유효기간 보장
- Webhook 메시지 순서 역전으로 오래된 데이터가 최신을 덮어쓰는 문제를 **버전 기반 순서 판별**으로 해결 → 캐시-원본 최종 일관성 보장
- 외부 PG(토스) 환불이 로컬 회수보다 먼저 실행돼 자금이 새는 경로를 **Saga 패턴(로컬 선커밋 → 외부 호출) + 멱등키·재시도**로 차단, 충전은 적립 실패 시 결제 취소로 설계 → 분산 트랜잭션 정합성 확보

#### 장애 격리 · 알림

- **Resilience4j 서킷브레이커**를 결제 쓰기/읽기/복구 경로별 독립 차단기로 분리, slow-call 기반 선제 감지로 타임아웃 누적 전 fail-fast → 장애 격리와 상태 복구 동시 확보
- 접속 상태별 알림 누락을 **SSE + FCM + DB 저장, 재연결 시 유실 이벤트 재전송**으로 해결 → 전 상태에서 알림 도달 보장

<br>

## 📬 Contact

[![Gmail](https://img.shields.io/badge/bill5500@naver.com-03C75A?style=flat-square&logo=naver&logoColor=white)](mailto:bill5500@naver.com)
<br>
