
import sys
from pathlib import Path

import grpc

GRPC_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(GRPC_DIR))

import service_pb2
import service_pb2_grpc


def main():
    with grpc.insecure_channel("localhost:50051") as channel:
        stub = service_pb2_grpc.AsetServerServiceStub(channel)

        request = service_pb2.ServerRequest(id=2)

        try:
            response = stub.GetServerById(request)
            server = response.server

            print("DATA SERVER DARI gRPC:")
            print("ID             :", server.id)
            print("Jumlah Core    :", server.jumlah_core)
            print("Kode Rak       :", server.kode_rak)
            print("Nama Server    :", server.nama_server)
            print("Aktif          :", server.aktif)
            print("Penggunaan CPU :", server.penggunaan_cpu)

        except grpc.RpcError as error:
            print("Terjadi kesalahan:", error.details())


if __name__ == "__main__":
    main()
