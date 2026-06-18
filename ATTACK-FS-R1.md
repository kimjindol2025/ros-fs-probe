# ATTACK-FS-R1 — ros-fs-probe (ROS Round 4, 도메인=Filesystem, 2026-06-18)
## B Red Team — 시간축 실측 (Round 3 결손=시간축을 이번에 채움)
fix_level 0→5 순차, 매 단계 R1~R4 전부 발사. dominant=최저 VUL층.
```
lvl  R1  R2  R3  R4 | dominant
 0  VUL VUL VUL VUL | L1
 1   .  VUL VUL VUL | L2
 2   .   .  VUL VUL | L3
 3   .   .   .  VUL | L4
 4   .   .   .   .  | none
```
dominant 궤적: **L1 → L2 → L3 → L4 → none** (한 층씩 단조 이동, [OBSERVED 실행]).

## Law break 시도 (Rule 0: 증명 말고 깨라)
- H1(L1 고쳐도 L1 dominant): 재현X
- H2(L2 고쳐도 L2' dominant): 재현X
- H3(fix 쌓아도 상위층 안나타남): 재현X (L1~L4 순차 출현)
- **H4(저층 회귀): 조건부 재현.** retention safe=True(제거형/경계정합)=손실0 / safe=False(경계무시 추가형)=L3 회귀 데이터손실 [REPRODUCED]. → 단조성은 '올바른 fix'에서만. Pattern4(추가형=공격면)와 동일 메커니즘.

## C Auditor — 자기 가설 정면 공격 (자기충족 비판)
비판: "fix_level을 L1→L4 누적 설계했으니 dominant가 그 순서로 가는 건 자기충족 아닌가?"
실측(fix를 독립 집합으로, 순서 섞기):
```
fixes=[]      → dominant=L1
fixes=[3]     → dominant=L1   (L3만 고침: dominant 영향 0)
fixes=[4]     → dominant=L1   (L4만 고침: 영향 0)
fixes=[1]     → dominant=L2
fixes=[1,3]   → dominant=L2   (L2 건너뜀: L3 fix 안 보임)
fixes=[1,2,4] → dominant=L3   (L3 건너뜀: L4 fix 안 보임)
fixes=[1,2,3] → dominant=L4
```
**격파: dominant는 항상 '가장 낮은 미해결 층'. 고층 fix는 저층 VUL이면 dominant 불변.**
단조 순서는 설계자 배치가 아니라 **masking(저층이 고층을 가림)** 의존성이 강제. L1 미해결이면 L2~L4 다 고쳐도 dominant=L1로 고정 = 고층은 관측조차 불가.

## C 6질문
1. 실제: dominant L1→L4 단조 이동 + 순서섞기 masking 실측. 2. 주장: minifs가 실제 FS(ext4) 대표는 모델 가정. 3. 잠재 공존: 예(fixes=[] 전부 VUL). 4. dominant 이동: 예(시간축). 5. 저층 회귀: 올바른fix 없음/잘못된fix 있음(경계조건). 6. 정제(존재≠지배) 살아남나: 예 + masking 메커니즘으로 강화.
