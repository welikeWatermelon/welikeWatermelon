<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0B6623,50:2E8B57,100:7BC96F&height=200&section=header&text=Youngjun%20Kim&fontSize=54&fontColor=ffffff&fontAlignY=36&desc=Backend%20Developer&descSize=20&descAlignY=58" width="100%"/>

<a href="https://git.io/typing-svg"><img src="https://readme-typing-svg.demolab.com?font=Noto+Sans+KR&weight=600&size=22&duration=3500&pause=800&color=2E8B57&center=true&vCenter=true&width=640&height=40&lines=%EB%8B%B9%EC%97%B0%ED%95%B4+%EB%B3%B4%EC%9D%B4%EB%8A%94+%EA%B2%83%EB%8F%84+%ED%95%9C+%EB%B2%88+%EB%8D%94+%ED%99%95%EC%9D%B8%ED%95%A9%EB%8B%88%EB%8B%A4;%EA%B4%80%EC%84%B1%EB%B3%B4%EB%8B%A4+%ED%98%84%EC%9E%AC+%EC%A1%B0%EA%B1%B4%EC%97%90+%EB%A7%9E%EB%8A%94+%EA%B8%B0%EC%88%A0%EC%9D%84+%EA%B3%A0%EB%A6%85%EB%8B%88%EB%8B%A4;AI%EB%8A%94+%EA%B5%AC%ED%98%84+%EB%8F%84%EA%B5%AC%2C+%EC%84%A4%EA%B3%84%EC%99%80+%EA%B2%80%EC%A6%9D%EC%9D%80+%EC%A7%81%EC%A0%91" alt="typing"/></a>

<a href="https://velog.io/@k_joon_/posts"><img src="https://img.shields.io/badge/Velog-20C997?style=flat-square&logo=velog&logoColor=white"/></a>
<a href="https://bill5500.tistory.com"><img src="https://img.shields.io/badge/Tistory-000000?style=flat-square&logo=tistory&logoColor=white"/></a>
<a href="mailto:bill5500@naver.com"><img src="https://img.shields.io/badge/bill5500@naver.com-03C75A?style=flat-square&logo=naver&logoColor=white"/></a>
<a href="https://solved.ac/bill5500"><img src="http://mazassumnida.wtf/api/mini/generate_badge?boj=bill5500"/></a>

</div>

<br>

> 당연해 보이는 것도 한 번 더 확인하고 결정하는 백엔드 개발자입니다.  
> 관성적 도입보다 현재 조건에 맞는 기술을 따지고, AI는 구현 도구로 쓰되 설계와 검증은 직접 맡습니다.

<br>

## 🛠 Tech Stack

| | |
|:--|:--|
| **Backend** | <img src="https://img.shields.io/badge/Java-007396?style=flat-square&logo=openjdk&logoColor=white"/> <img src="https://img.shields.io/badge/Spring_Boot-6DB33F?style=flat-square&logo=springboot&logoColor=white"/> <img src="https://img.shields.io/badge/Spring_Data_JPA-6DB33F?style=flat-square&logo=spring&logoColor=white"/> <img src="https://img.shields.io/badge/Spring_AI-6DB33F?style=flat-square&logo=spring&logoColor=white"/> <img src="https://img.shields.io/badge/WebFlux(Netty)-6DB33F?style=flat-square&logo=spring&logoColor=white"/> <img src="https://img.shields.io/badge/Resilience4j-555555?style=flat-square"/> |
| **Database** | <img src="https://img.shields.io/badge/PostgreSQL(pg__trgm,_pgvector)-4169E1?style=flat-square&logo=postgresql&logoColor=white"/> <img src="https://img.shields.io/badge/MySQL-4479A1?style=flat-square&logo=mysql&logoColor=white"/> <img src="https://img.shields.io/badge/Redis-DC382D?style=flat-square&logo=redis&logoColor=white"/> <img src="https://img.shields.io/badge/Caffeine-555555?style=flat-square"/> |
| **Infra** | <img src="https://img.shields.io/badge/AWS_EC2-FF9900?style=flat-square&logo=amazonec2&logoColor=white"/> <img src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white"/> <img src="https://img.shields.io/badge/Docker_Compose-2496ED?style=flat-square&logo=docker&logoColor=white"/> <img src="https://img.shields.io/badge/Nginx-009639?style=flat-square&logo=nginx&logoColor=white"/> <img src="https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white"/> |
| **Monitoring** | <img src="https://img.shields.io/badge/k6-7D64FF?style=flat-square&logo=k6&logoColor=white"/> <img src="https://img.shields.io/badge/JFR-007396?style=flat-square&logo=openjdk&logoColor=white"/> <img src="https://img.shields.io/badge/Prometheus-E6522C?style=flat-square&logo=prometheus&logoColor=white"/> <img src="https://img.shields.io/badge/Grafana-F46800?style=flat-square&logo=grafana&logoColor=white"/> |
| **AI** | <img src="https://img.shields.io/badge/Claude_Code-D97757?style=flat-square&logo=claude&logoColor=white"/> <img src="https://img.shields.io/badge/OpenAI_API(GPT,_Embedding)-412991?style=flat-square&logo=openai&logoColor=white"/> |

<br>

## 📂 Projects

### 💊 약쏙 — AI 영양제 추천 서비스
`2026.10 ~ 2026.11` · `6인 팀` · `Java` `Spring Boot` `Spring AI` `OpenAI` `MySQL` `Redis`

맞춤 설문으로 필요한 성분, 증상 대화로 제품 추천. LLM 입출력을 서버에서 검증  
**담당** · AI 추천 백엔드 설계/개발 (맞춤 설문 · 증상 대화 · LLM 보안)

- 용량 계산을 LLM에서 서버(KDRI 기준표)로 옮김 → 성분 용량 오류율 **75% → 0%** (실제 API, 평가 설문 32건)
- 약사 유튜브 73편 리뷰를 임베딩, 서버 메모리에서 코사인 유사도 비교 → 증상 문장으로 제품 추천
- 인젝션 테스트 36건 **100% 차단**, 모델 라우팅으로 요청당 비용 **$0.005 → $0.003**

**[📎 자세히 보기 →](https://github.com/welikeWatermelon/pro-medicine)**

<br>

### 🍈 MelonMe — 치료사 자료 공유 · 커뮤니티 플랫폼
`2026.01 ~ 현재` · `7인 팀(백엔드 2)` · `Java` `Spring Boot` `PostgreSQL` `pgvector` `WebFlux` `Redis`

17개 도메인 모놀리식, SSE 알림 서버만 분리 · 🔗 
**담당** · 검색 · SSE 알림 서버 · 도메인 의존 구조 정리

- pg_trgm + GIN, pgvector HNSW로 키워드/의미 검색 → 응답 **314ms → 0.3ms**, 추가 서버 0대
- Facade + 도메인 이벤트로 서비스 간 순환 참조 **0건**
- SSE 전송만 WebFlux 서버로 분리 → 동시 연결 **6,268(OOM) → 20,000**, 연결당 힙 74% 감소

**[📎 자세히 보기 →](https://github.com/welikeWatermelon/therapist_community_BE)**

<br>

### 🔖 KEEPING — QR 기반 매장 포인트 선결제 서비스
`SSAFY 2025` + `개선 개인 진행 2026` · `백엔드 3 · 프론트 3` · `Java` `Spring Boot` `MySQL` `Redis` `Resilience4j` `k6`

결제 서버와 지갑 서버가 각자 DB를 갖는 MSA 구조  
**담당** · 결제 서버 · 분산 결제 정합성/복구 · 성능 개선 · 포인트 원장

- 차감 응답이 끊긴 결제를 `UNCERTAIN`으로 두고 복구 → **21건 자동 정리**, 잔액 불일치 **0건**
- Caffeine 캐시 + JOIN FETCH로 DB 왕복 6.9 → 3.7회 → 서버 1대 그대로 결제 성공률 **74% → 100%**
- 충전 단위(Lot) FIFO 원장 + 조건부 원자 차감, 결제·환불 56건 테스트 후 합계 일치

**[📎 자세히 보기 →](https://github.com/welikeWatermelon/keeping-backend)**

<br>

## ✍️ Recent Posts

<table><tr><td valign="top" width="50%">

#### Velog
<!-- VELOG:START -->[약쏙 LLM 앞뒤 검증 — 버전마다 서버로 옮긴 판단들](https://velog.io/@k_joon_/yakssok-llm-validation) <sub>2026.11.13</sub>  
[약쏙 V6·V7·V7.1 — 지운 것과 남긴 기록 &lpar;리팩토링, 추천 기록&rpar;](https://velog.io/@k_joon_/yakssok-v6-v7) <sub>2026.11.13</sub>  
[약쏙 V5 — LLM을 남의 데이터로, 무제한으로 못 쓰게 막기 &lpar;소유권, 사용량, 프롬프트 인젝션&rpar;](https://velog.io/@k_joon_/yakssok-v5-security) <sub>2026.11.13</sub>  
[약쏙 Version 4 — 증상 문장으로 추천하는 대화창 &lpar;MySQL에 벡터 저장, Java로 코사인&rpar;](https://velog.io/@k_joon_/yakssok-version4) <sub>2026.11.13</sub>  
[약쏙 V2.5와 Version 3 — 약사 리뷰로 제품 추천, 요청 때 LLM 호출은 0회](https://velog.io/@k_joon_/yakssok-version3) <sub>2026.11.13</sub>  
<!-- VELOG:END -->
➡️ [velog.io/@k_joon_](https://velog.io/@k_joon_/posts)

</td><td valign="top" width="50%">

#### Tistory
<!-- TISTORY:START -->
<!-- TISTORY:END -->
➡️ [bill5500.tistory.com](https://bill5500.tistory.com)

</td></tr></table>

<br>

## ⏰ When I Code

<!--START_SECTION:commits-->
**🌃 저녁(18-24시)에 커밋을 가장 많이 해요**

```text
🌞 아침 06-12시  139 commits   ███░░░░░░░░░░░░░░░░░░░░░░   12.29 %
🌆 낮 12-18시    363 commits   ████████░░░░░░░░░░░░░░░░░   32.10 %
🌃 저녁 18-24시  365 commits   ████████░░░░░░░░░░░░░░░░░   32.27 %
🌙 새벽 00-06시  264 commits   ██████░░░░░░░░░░░░░░░░░░░   23.34 %
```

📅 **화요일에 가장 많이 작업해요**

```text
월요일           153 commits   ███░░░░░░░░░░░░░░░░░░░░░░   13.53 %
화요일           291 commits   ██████░░░░░░░░░░░░░░░░░░░   25.73 %
수요일           189 commits   ████░░░░░░░░░░░░░░░░░░░░░   16.71 %
목요일           173 commits   ████░░░░░░░░░░░░░░░░░░░░░   15.30 %
금요일           138 commits   ███░░░░░░░░░░░░░░░░░░░░░░   12.20 %
토요일            76 commits   ██░░░░░░░░░░░░░░░░░░░░░░░    6.72 %
일요일           111 commits   ██░░░░░░░░░░░░░░░░░░░░░░░    9.81 %
```

💻 **저장소 주 언어**

```text
Java                14 repos   ████████████████░░░░░░░░░   63.64 %
JavaScript           3 repos   ███░░░░░░░░░░░░░░░░░░░░░░   13.64 %
Python               3 repos   ███░░░░░░░░░░░░░░░░░░░░░░   13.64 %
Jupyter Notebook     1 repos   █░░░░░░░░░░░░░░░░░░░░░░░░    4.55 %
Vue                  1 repos   █░░░░░░░░░░░░░░░░░░░░░░░░    4.55 %
```

<sub>공개 커밋 1131건 기준 · 2026-12-12 16:43 KST 자동 갱신</sub>

<!--END_SECTION:commits-->

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/welikeWatermelon/welikeWatermelon/output/github-snake-dark.svg">
  <img alt="contribution snake" src="https://raw.githubusercontent.com/welikeWatermelon/welikeWatermelon/output/github-snake.svg">
</picture>

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0B6623,50:2E8B57,100:7BC96F&height=120&section=footer" width="100%"/>
