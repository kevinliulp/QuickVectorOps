"""Minimal CLI for interacting with the QuickVectorOps helper suite."""

from __future__ import annotations

import argparse
from typing import List

from .core import VectorOps


def _parse_vector(value: str) -> List[float]:
    return [float(item.strip()) for item in value.split(",") if item.strip()]


def _describe_operations() -> str:
    return (
        "dot: compute dot product; blend: interpolate between A and B; "
        "normalize: normalize a single vector."
    )


def main() -> None:
    parser = argparse.ArgumentParser(
        description="QuickVectorOps CLI",
        epilog=_describe_operations(),
    )
    parser.add_argument("--operation", choices=["dot", "blend", "normalize"], default="dot")
    parser.add_argument("--vec-a", required=True, type=_parse_vector, help="First vector as comma-separated floats.")
    parser.add_argument("--vec-b", type=_parse_vector, help="Second vector when needed.")
    parser.add_argument("--ratio", type=float, default=0.5, help="Blend ratio used for interpolation.")
    parser.add_argument("--pipeline", action="store_true", help="Run vector pipeline on baseline.")

    args = parser.parse_args()
    ops = VectorOps(args.vec_a)

    if args.operation == "dot":
        if not args.vec_b:
            parser.error("dot operation requires --vec-b")
        result = ops.dot(args.vec_a, args.vec_b)
    elif args.operation == "blend":
        if not args.vec_b:
            parser.error("blend operation requires --vec-b")
        result = ops.blend(args.vec_a, args.vec_b, args.ratio)
    else:
        result = ops.normalize(args.vec_a)

    if args.pipeline:
        pipeline = [VectorOps.normalize, lambda v: VectorOps.blend(v, args.vec_a, 0.2)]
        result = ops.pipeline(pipeline)

    print(result)
