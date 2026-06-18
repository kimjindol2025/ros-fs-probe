# Monotonic Escalation v3 — masking 메커니즘 (ROS Round 4)
## 진화
- v1: 실패는 제거되지 않고 더 높은 추상층으로 단조 이동.
- v2: 4층 항상 공존. fix는 결함을 만들지 않고 dominant만 위로 민다. 단조성=제거 순서지 존재 순서 아님.
- **v3: 단조 순서는 masking이 강제한다.** 저층 실패가 고층 실패를 *가린다* — 저층 해결 전엔 고층이 관측조차 불가. dominant=항상 최저 미해결 층. (Filesystem 순서섞기 실측으로 자기충족 비판 격파.)
## 경계조건 (H4)
단조성은 **올바른(제거형/경계정합) fix**에서만 성립. **잘못된(경계무시 추가형) fix는 저층 회귀**를 만든다(retention safe=False → L3 drift 회귀 [REPRODUCED]). = Pattern4(추가형 fix=공격면)와 동일.
## 도메인 현황
- Security: Full (flvax 5R + sec-state 3R, 시간축 라운드별 실측)
- Database: Partial (구조 재현, 시간축 1R)
- Filesystem: **Full** (시간축 dominant 이동 + masking 메커니즘 + 자기충족 격파)
## Status: LAW (within ROS model domains)
3 도메인서 L1~L4 사다리 + dominant masking 재현, 반례공격(H1~H4) 생존, 자기충족 격파.
**정직한 OPEN(아직 닫지 않음):**
- (a) DB는 Partial — FS 방법(시간축+순서섞기)으로 재실행하면 Full 가능, 미실행.
- (b) 모든 실측이 자작 toy 모델 안. 실제 시스템(ext4/sqlite/postgres)·독립 구현자 재현 0.
→ "ROS 모델 내 Law"로 승격, "실세계 일반화 Law"는 (a)(b) 닫을 때까지 OPEN.
## 최종 질문 답
좋은 수정은 실패를 제거하는가? → **아니다.** 이미 존재하던 더 높은 추상층의 실패를 *가림을 벗겨* 지배적으로 드러낸다. 저층 fix는 데이터를 안 바꾸고 *관측 가능성*을 바꾼다.
