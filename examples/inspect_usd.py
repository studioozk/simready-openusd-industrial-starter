"""Minimal OpenUSD stage inspector for SimReady Industrial assets and scenes."""

import sys
from pxr import Usd, UsdGeom


def main() -> None:
    if len(sys.argv) < 2:
        sys.exit(f"Usage: python {sys.argv[0]} <path/to/stage.usd[a|c]>")

    stage = Usd.Stage.Open(sys.argv[1])
    if stage is None:
        sys.exit(f"Error: failed to open USD stage: {sys.argv[1]}")

    prim_count = sum(1 for _ in stage.Traverse())
    print(f"Stage:          {sys.argv[1]}")
    print(f"UpAxis:         {UsdGeom.GetStageUpAxis(stage)}")
    print(f"MetersPerUnit:  {UsdGeom.GetStageMetersPerUnit(stage)}")
    print(f"Total Prims:    {prim_count}")


if __name__ == "__main__":
    main()
