# OPEN — A Builder가 모른다고 선언
- fix_level=0에서 health=ok는 거짓 가능성 있음(검증 안 함) → B가 R1로 확인.
- restore의 snapshot+log 경계가 fix_level<3에서 정합한지 모름 → B R3.
- retention이 fix_level<4에서 정책 부재인지, 위험한지 모름 → B R4.
- rename storm/partial restore/path norm 영향 미관측 → B R5/R6/R8.
