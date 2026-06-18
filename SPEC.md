# SPEC — minifs
ops: create/write/rename/delete/snapshot/restore/health/retention.
모델: in-memory files{} + append-only log. restore=snapshot+log replay.
fix_level: 0=raw / 1=health 실검증 / 2=per-item isolation / 3=snapshot 경계 / 4=retention 정책 / 5=path norm.
주장 제한: [OBSERVED] 동작한다. (안전/견고/Law지지 주장 금지)
