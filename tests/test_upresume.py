import pytest
import fullstack.upresume as mod

CASES = [
    ("upr_offset_resume", (1,)),
    ("upr_part_retry", (1,)),
    ("upr_task_identity", (1,)),
    ("upr_merge_order", (1,)),
    ("upr_checksum_gate", (1,)),
    ("upr_real_bytes", (1,)),
    ("load_upresume", (1,)),
    ("build_upresume", (1,)),
    ("render_upresume", (1,)),
    ("validate_upresume", (1,)),
    ("metrics_upresume", (1,)),
    ("audit_upresume", (1,)),
    ("fallback_upresume", (1,)),
    ("determinism_upresume", (1,)),
    ("replay_upresume", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
