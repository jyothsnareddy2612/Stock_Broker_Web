from concurrent import futures
import sys
from pathlib import Path

import grpc
from grpc_tools import protoc

from src.core.config import get_settings
from src.services.risk_service import validate_order

settings = get_settings()
backend_root = Path(__file__).resolve().parents[2]
proto_dir = backend_root / "protos"


def ensure_generated() -> None:
    result = protoc.main(
        [
            "",
            f"-I{proto_dir}",
            f"--python_out={proto_dir}",
            f"--grpc_python_out={proto_dir}",
            str(proto_dir / "risk_management.proto"),
        ]
    )
    if result != 0:
        raise RuntimeError("Failed to generate gRPC Python files")


ensure_generated()
sys.path.insert(0, str(proto_dir))

import risk_management_pb2  # type: ignore  # noqa: E402
import risk_management_pb2_grpc  # type: ignore  # noqa: E402


class RiskManagementService(risk_management_pb2_grpc.RiskManagementServicer):
    def CheckOrderValidity(self, request, context):  # noqa: N802
        result = validate_order(request.user_id, request.order_amount)
        return risk_management_pb2.OrderResponse(
            is_valid=result["is_valid"],
            message=result["message"],
        )


def serve() -> None:
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    risk_management_pb2_grpc.add_RiskManagementServicer_to_server(RiskManagementService(), server)
    server.add_insecure_port(f"{settings.grpc_host}:{settings.grpc_port}")
    server.start()
    print(f"gRPC server running at {settings.grpc_host}:{settings.grpc_port}")
    server.wait_for_termination()


if __name__ == "__main__":
    serve()
