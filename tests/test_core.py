from quickvectorops.core import VectorOps


def test_normalize_returns_unit_length():
    base = VectorOps.normalize([3.0, 4.0])
    assert round(base[0] ** 2 + base[1] ** 2, 4) == 1.0


def test_dot_matches_manual_calculation():
    a = [1.0, 2.5, -0.5]
    b = [2.0, -1.0, 5.0]
    assert VectorOps.dot(a, b) == (1.0 * 2.0 + 2.5 * -1.0 + -0.5 * 5.0)


def test_blend_respects_ratio():
    a = [0.0, 1.0]
    b = [1.0, 0.0]
    blended = VectorOps.blend(a, b, 0.25)
    assert blended == [0.25, 0.75]


def test_pipeline_applies_processors():
    ops = VectorOps([1.0, 1.0])
    pipeline = [
        VectorOps.normalize,
        lambda nxt: VectorOps.blend(nxt, [1.0, 0.0], 0.5),
    ]
    result = ops.pipeline(pipeline)
    assert len(result) == 2
