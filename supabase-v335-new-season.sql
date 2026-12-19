-- v335 (2026-12-19): 난이도 5개 -> 3개(쉬움/어려움/갓) + 밸런스 변경으로 새 랭킹 시즌 시작.
-- 적용 결과: 127개 숨김, 남은 공개 기록 0 (전체 129). 예전 기록은 지우지 않고 랭킹에서만 숨김 (되돌리려면 hidden=false 로, 시각 기준 where created_at < ...).
update public.punch_tower_scores set hidden = true where not hidden;
