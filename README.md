# 안녕하세요, 김영준입니다

> 당연해 보이는 것도 한 번 더 확인하고 결정하는 백엔드 개발자입니다.  
> 관성적 도입보다 현재 조건에 맞는 기술을 따지고, AI는 구현 도구로 쓰되 설계와 검증은 직접 맡습니다.

Velog : [https://velog.io/@k_joon_
](https://velog.io/@k_joon_/posts)
<br>

## 🛠 Tech Stack

**Backend**  
![Java](https://img.shields.io/badge/Java-007396?style=flat-square&logo=openjdk&logoColor=white)
![Spring Boot](https://img.shields.io/badge/Spring_Boot-6DB33F?style=flat-square&logo=springboot&logoColor=white)
![Spring Data JPA](https://img.shields.io/badge/Spring_Data_JPA-6DB33F?style=flat-square&logo=spring&logoColor=white)
![Spring AI](https://img.shields.io/badge/Spring_AI-6DB33F?style=flat-square&logo=spring&logoColor=white)
![WebFlux](https://img.shields.io/badge/WebFlux(Netty)-6DB33F?style=flat-square&logo=spring&logoColor=white)
![Resilience4j](https://img.shields.io/badge/Resilience4j-555555?style=flat-square)

**Database**  
![PostgreSQL](https://img.shields.io/badge/PostgreSQL(pg__trgm,_pgvector)-4169E1?style=flat-square&logo=postgresql&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=flat-square&logo=mysql&logoColor=white)
![Redis](https://img.shields.io/badge/Redis-DC382D?style=flat-square&logo=redis&logoColor=white)
![Caffeine](https://img.shields.io/badge/Caffeine-555555?style=flat-square)

**Infra**  
![AWS EC2](https://img.shields.io/badge/AWS_EC2-FF9900?style=flat-square&logo=amazonec2&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white)
![Docker Compose](https://img.shields.io/badge/Docker_Compose-2496ED?style=flat-square&logo=docker&logoColor=white)
![Nginx](https://img.shields.io/badge/Nginx-009639?style=flat-square&logo=nginx&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white)

**Monitoring**  
![k6](https://img.shields.io/badge/k6-7D64FF?style=flat-square&logo=k6&logoColor=white)
![JFR](https://img.shields.io/badge/JFR-007396?style=flat-square&logo=openjdk&logoColor=white)
![Prometheus](https://img.shields.io/badge/Prometheus-E6522C?style=flat-square&logo=prometheus&logoColor=white)
![Grafana](https://img.shields.io/badge/Grafana-F46800?style=flat-square&logo=grafana&logoColor=white)

**AI**  
![Claude Code](https://img.shields.io/badge/Claude_Code-D97757?style=flat-square&logo=claude&logoColor=white)
![OpenAI API](https://img.shields.io/badge/OpenAI_API(GPT,_Embedding)-412991?style=flat-square&logo=openai&logoColor=white)

<br>

## 📂 Projects

### 💊 약쏙

> AI 영양제 추천 서비스 `2026.10 ~ 2026.11`  
> 설문 · 맞춤 질문 · 증상 대화 기반 추천. LLM 앞뒤를 서버가 검증하는 구조  
> `Java` `Spring Boot` `Spring AI` `OpenAI(gpt-6.1-sol, gpt-6-luna, text-embedding-3-small)` `MySQL` `Redis` `Nginx` `Docker Compose` `AWS EC2`  
> 4인 팀

**담당** · AI 추천 백엔드 설계/개발 (성분 추천 · 증상 대화 추천 · LLM 보안)

#### 01. 성분 추천 — 판단은 LLM, 용량/안전은 서버

`실제 GPT 추천 32회 · 금기/용량 오류 0건`

- **문제** · LLM 출력 형식이 매번 같지 않음, 용량 오계산, 금기 성분 노출
- **해결**
  - LLM은 맞춤 질문 생성과 필요한 성분 판단만 담당. 질문 흐름은 서버가 상태 태그로 다음 주제를 정함
  - 출력 형식: OpenAI `response_format`(JSON Schema, `strict`)로 생성 단계에서 강제, 성분은 **enum(서비스 성분 코드 24개)**으로 제한
  - 서버 검증: 성분 중복, 순위 연속, 용량/단위 짝을 확인하고 실패하면 **틀린 이유를 붙여 1회 재요청**. 그래도 실패하면 결과를 내보내지 않음
  - 용량: LLM이 아닌 서버가 **KDRI(한국인 영양소 섭취기준) 표**로 계산
  - 금기: 서버 **규칙 엔진**이 복용 약/질환에 걸리는 성분을 차단하고, 같은 규칙을 "추천 금지 목록"으로 프롬프트에도 반영
- **고민** · LLM 출력은 일관성을 보장할 수 없음 → 안전과 직결되는 판단(용량, 금기)은 테스트할 수 있는 서버 코드로 처리
- **성과** · 오류 주입 모의 응답 기준 형식 실패 **20% → 0%**, 용량 오류 **36% → 0%**, 금기 위반 **26% → 0%**. 실제 GPT 32회에서 금기/용량 오류 **0건**

#### 02. 증상 대화 추천 — 인기순 → 약사 리뷰 임베딩 유사도

`약사 8명 리뷰 91건 · 유사도 ≥ 0.3`

- **문제** · 설문은 정해진 선택지만 받아 지금 겪는 증상을 반영하지 못하고, 제품은 증상과 무관한 인기순 추천
- **해결**
  - 데이터 준비(월 1회 배치): 약사 유튜브 **8채널 60편** 자막에서 LLM으로 추천 근거 추출 → 임베딩 후 MySQL 저장
  - 요청 처리: 증상 문장을 LLM이 약·질환·응급 여부 JSON으로 정리 → 코사인 유사도 **0.3 이상** 리뷰만 사용 → **약사별 1표**와 최신성으로 점수화 → 금기 필터
  - 결과: 성분 카드 최대 3개, 카드당 제품 최대 3개
  - 응급 증상은 추천 없이 병원/119 안내, 유사 리뷰가 0건이면 대화 내용으로 기존 성분 추천을 비동기 실행(폴백)
- **트레이드오프** · 벡터 DB 대신 **인메모리 계산** (1536차원 기준 1만 건이어도 약 60MB). 저장소를 인터페이스(`ReviewVectorIndex`)로 분리해 규모가 커지면 교체 가능
- **성과** · 영상 60편 → 언급 227건 → 제품 87종 구조화, 증상 문장 기반 제품 추천 경로 추가

#### 03. LLM 보안 — 프롬프트 인젝션 이중 방어, 모델 라우팅

`직접 만든 공격 문장 36개 · 정상 문장 8개`

- **문제** · 시스템 지시 탈취, 복용 약 누락 유도, IDOR, 무제한 호출
- **해결**
  - 입력: 사용자 입력을 구분자 태그로 감싸 지시가 아닌 데이터로만 처리(입력 속 태그 문자열은 제거). LLM 호출 전 **인젝션 문구 사전 차단**(공백·특수문자 제거 후 매칭)
  - 출력: 스키마/enum 검증, 화면 안내는 LLM 문장 대신 **서버 고정 문구**만 노출
  - 복용 약: 서버가 원문에서 약 이름을 **다시 추출**해 LLM 결과와 합집합 → LLM이 약을 빠뜨려도 금기 필터에 반영
  - 접근: 소유권 검증(남의 데이터는 **404**), Nginx IP 제한, `LlmGuard`(사용자별 분당 10회/하루 100회, 진행 중 1건, 기능별 하루 호출 수, 인젝션 경고 누적 시 정지)
  - 비용: 복용 약/질환이 있거나 안전 규칙 3개 이상 해당하면 기본 모델, 나머지는 경량 모델로 **라우팅**
- **고민** · LLM 단계 방어는 완벽할 수 없음 → 복용 약처럼 안전과 직결되는 값은 서버가 한 번 더 채움. 사전 필터는 명백한 공격 문구만 넣어 오탐 방지
- **성과** · 공격 문장 36개 **100% 차단**, 정상 문장 8개 **오탐 0건**. 라우팅 시 32건 중 13건 경량 처리, 요청당 비용 **$0.0051 → $0.0031**

<br>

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
