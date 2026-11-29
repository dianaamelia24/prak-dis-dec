
import sqlite3
from pathlib import Path

import strawberry
from fastapi import FastAPI
from strawberry.fastapi import GraphQLRouter

# Lokasi database tugas sebelumnya (folder 08)
DB_PATH = (
    Path(__file__).resolve().parents[4]
    / "08"
    / "departemen-sdm.db"
)


@strawberry.type
class AsetServer:
    id: int
    jumlah_core: int
    kode_rak: str
    nama_server: str
    aktif: bool
    penggunaan_cpu: float


def ambil_semua_server() -> list[AsetServer]:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row

    try:
        rows = conn.execute(
            "SELECT * FROM aset_server ORDER BY id"
        ).fetchall()

        return [
            AsetServer(
                id=row["id"],
                jumlah_core=row["jumlah_core"],
                kode_rak=row["kode_rak"],
                nama_server=row["nama_server"],
                aktif=bool(row["aktif"]),
                penggunaan_cpu=row["penggunaan_cpu"],
            )
            for row in rows
        ]
    finally:
        conn.close()


@strawberry.type
class Query:
    @strawberry.field
    def semua_server(self) -> list[AsetServer]:
        return ambil_semua_server()


schema = strawberry.Schema(query=Query)

graphql_app = GraphQLRouter(schema)

app = FastAPI(title="GraphQL Aset Server")
app.include_router(graphql_app, prefix="/graphql")
