import sys
import sqlite3
from pathlib import Path
from concurrent import futures

import grpc

GRPC_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(GRPC_DIR))

import service_pb2
import service_pb2_grpc

DB_PATH = Path(__file__).resolve().parents[4] / "08" / "departemen-sdm.db"


class AsetServerService(service_pb2_grpc.AsetServerServiceServicer):
    def GetServerById(self, request, context):
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row

        try:
            row = conn.execute(
                "SELECT * FROM aset_server WHERE id = ?",
                (request.id,)
            ).fetchone()

            if row is None:
                context.abort(
                    grpc.StatusCode.NOT_FOUND,
                    "Data server tidak ditemukan"
                )

            server = service_pb2.AsetServer(
                id=row["id"],
                jumlah_core=row["jumlah_core"],
                kode_rak=row["kode_rak"],
                nama_server=row["nama_server"],
                aktif=bool(row["aktif"]),
                penggunaan_cpu=row["penggunaan_cpu"]
            )

            return service_pb2.ServerResponse(server=server)
        finally:
            conn.close()


def serve():
    server = grpc.server(
        futures.ThreadPoolExecutor(max_workers=10)
    )

    service_pb2_grpc.add_AsetServerServiceServicer_to_server(
        AsetServerService(), server
    )

    server.add_insecure_port("[::]:50051")
    server.start()

    print("gRPC server berjalan di port 50051")
    server.wait_for_termination()


if __name__ == "__main__":
    serve()
