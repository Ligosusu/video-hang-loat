#!/usr/bin/env python3
"""Start the self-hosted Vietnamese Video Hàng Loạt web studio."""
from __future__ import annotations

import argparse

from webapp.main import serve


def main() -> None:
    parser = argparse.ArgumentParser(description="Chạy Web UI Video Hàng Loạt")
    parser.add_argument("--host", default="127.0.0.1", help="Mặc định chỉ mở trên máy local")
    parser.add_argument("--port", type=int, default=8000)
    args = parser.parse_args()
    serve(args.host, args.port)


if __name__ == "__main__":
    main()
